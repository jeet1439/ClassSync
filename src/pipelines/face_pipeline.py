import dlib
import numpy as np
import face_recognition_models
from sklearn.svm import SVC
import stremlit as st
from src.database.db import get_all_students


# Cache the dlib models so they are loaded only once (improves performance)
@st.cache_resource
def load_dlib_models():
    # Face detector (HOG-based frontal face detector)
    detector = dlib.get_frontal_face_detector()

    # Shape predictor (detects facial landmarks like eyes, nose, etc.)
    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    # Face recognition model (used to generate 128-d embeddings)
    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    # Return all loaded models
    return detector, sp, facerec


# Convert an image into face embeddings (numerical representation of faces)
def get_face_embedding(image_np):
    detector, sp, facerec = load_dlib_models()
    
    # Detect all faces in the image
    faces = detector(image_np, 1)

    encodings = []
    for face in faces:
        # Get facial landmarks for each detected face
        shape = sp(image_np, face)

        # Generate a 128-d face embedding vector
        face_descriptor = facerec.compute_face_descriptor(image_np, shape, 1)

        # Store embedding as numpy array
        encodings.append(np.array(face_descriptor))
    
    # Return list of embeddings (one per detected face)
    return encodings


# Train and cache the SVM model using stored student embeddings
@st.cache_resource
def get_trained_modal():
    X = []  # Feature vectors (face embeddings)
    Y = []  # Labels (student IDs)

    # Fetch all students from database
    students_db = get_all_students()

    # If no students exist, return None
    if not students_db:
        return None

    # Extract embeddings and labels from database
    for student in students_db:
        embedding = student.get("face_embedding")
        if embedding:
            X.append(np.array(embedding))  # Add embedding
            Y.append(student.get('student_id'))  # Add corresponding ID

    # If no valid embeddings found, return None
    if len(X) == 0:
        return None

    # Create SVM classifier
    clf = SVC(kernel='linear', probability=True, class_weight='balanced')    

    try: 
        # Train classifier using embeddings (X) and labels (Y)
        clf.fit(X, Y)
    except Exception as e:
        st.error(f"Error training the model: {e}")
        return None            
    
    # Return trained model along with training data
    return {"clf": clf, "X": X, "Y": Y}


# Function to force retraining by clearing cache
def train_classifier():
    st.cache_resource.clear()  # Clear cached model
    modal_data = get_trained_modal()  # Retrain model
    return bool(modal_data)  # Return True if successful


# Predict attendance from a classroom image
def predict_attendance(class_image_np):
    # Get embeddings of all detected faces in the image
    encodings = get_face_embedding(class_image_np)

    detected_students = {}

    # Load trained model
    modal_data = get_trained_modal()

    # If model is not available, return empty result
    if not modal_data:
        return detected_students, [] , len(encodings)

    clf = modal_data['clf']
    X_train = modal_data['X']  
    Y_train = modal_data['Y']

    # Get unique list of all students in training data
    all_students = sorted(list(set(Y_train)))

    # Loop through each detected face embedding
    for encoding in encodings:
        # If more than 1 student exists, use classifier prediction
        if len(all_students) >= 2:
            predicted_id = int(clf.predict([encoding])[0])
        else:
            # If only one student, directly assign that student
            predicted_id = int(all_students[0])     

        # Get stored embedding of predicted student
        student_embedding = X_train[Y_train.index(predicted_id)]

        # Calculate Euclidean distance between embeddings
        best_match_score = np.linalg.norm(student_embedding - encoding)

        # Threshold to decide if face matches (lower = stricter)
        resemblance_threshold = 0.6

        # If match is strong enough, mark student as detected
        if best_match_score <= resemblance_threshold:
            detected_students[predicted_id] = True

    # Return:
    # 1. detected students
    # 2. all known students
    # 3. number of faces detected
    return detected_students, all_students, len(encodings)