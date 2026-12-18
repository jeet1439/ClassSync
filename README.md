# Attendance recognition pipelines

This README covers the face and voice recognition code in `src/pipelines`. The two pipelines turn an image or a piece of audio into an embedding, then compare it with student profiles saved in the database.

## Face pipeline

The face pipeline uses dlib's frontal face detector and face recognition model. `load_dlib_models()` loads those models once and caches them for reuse. Given an RGB image as a NumPy array, `get_face_embeddings()` detects faces, finds facial landmarks for each one, and turns each face into a 128-number descriptor. It returns one descriptor per detected face, so a classroom photo can produce several at once.

For recognition, `get_trained_model()` reads the students' saved face embeddings and student IDs from the database. It fits a linear support vector classifier to those examples and caches the result. When a new face is checked, `predict_attendance()` gets its descriptor, asks the classifier for a likely student ID when there are at least two registered students, and compares the descriptor with a saved descriptor for that student. The comparison uses Euclidean distance; the face is accepted only when that distance is at most `0.6`. With just one registered student, the classifier is skipped and the face is compared with that student's saved descriptor directly.

The function returns three things: a map of recognized student IDs, the IDs represented in the trained model, and the number of faces found. The student login uses this result to recognize one face. The teacher attendance flow runs the same check over each classroom photo. During student registration, the first detected face descriptor is saved as the student’s face profile. `train_classifier()` clears the cached model so it will be rebuilt with the new profile.

## Voice pipeline

The voice pipeline uses librosa to read audio and Resemblyzer to create speaker embeddings. `get_voice_embedding()` loads the recording at 16 kHz, preprocesses it, and embeds the utterance. Student registration can save this embedding as an optional voice profile.

For attendance from a classroom recording, `process_bulk_audio()` loads the recording at 16 kHz and uses librosa's energy-based silence splitting (`top_db=30`) to find speech segments. Segments shorter than half a second are skipped. Each remaining segment is embedded and passed to `identify_speaker()`, which compares it against the supplied student profiles using a dot product. The default acceptance threshold is `0.65`. If the same student is identified in more than one segment, the pipeline keeps that student's highest similarity score. The result is a map from recognized student IDs to their best scores.

The voice attendance flow supplies profiles for students enrolled in the selected subject, so only those students are considered. Voice embedding and bulk processing errors are shown in the Streamlit interface; the functions return `None` or an empty result when processing fails.
