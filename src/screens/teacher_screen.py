import streamlit as st
from src.ui.base_layout import style_base_layout, style_background_dashboard
from src.database.db import check_teacher_exists, create_teacher, teachers_login

def teacher_screen():
    style_background_dashboard() 
    style_base_layout()    
    
    if 'teacher_data' in st.session_state:
        treacher_dashboard()
    elif 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type == 'login':
        teacher_screen_login()
    elif st.session_state.teacher_login_type == 'register':
        teacher_screen_register()


def treacher_dashboard():
    teacher_data = st.session_state.teacher_data
    
    st.header(f"""Welcome, {teacher_data['name']}!""")

def login_teacher(username, password):
    if not username or not password:
        st.error("Please enter both username and password")
        return False

    # Check if the teacher exists and the password is correct
    teacher = teachers_login(username, password)

    if teacher:
        st.session_state.user_role = 'teacher'
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True

    return False    
      

def teacher_screen_login():   

    st.markdown("""
    <div style="text-align: center; margin-top: 10px; margin-bottom: 20px;">
        <h2 style="color: #333;">Teacher Login</h2>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1]) 
    with col2:
        teacher_username = st.text_input("Username", key="login_username")
        teacher_pass = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", type="primary", use_container_width=True):
            if  login_teacher(teacher_username, teacher_pass):
                st.toast("Login successful!")
                import time
                time.sleep(1)
                st.rerun()
            else:
                st.error("Invalid username or password")    

        
        if st.button("Don't have an account? Register here", type="tertiary", key="to_register"):
            st.session_state.teacher_login_type = 'register'
            st.rerun()

def register_teacher(teacher_username, teacher_pass, teacher_name, teacher_pass_confirm):
    if not teacher_username or not teacher_pass or not teacher_name or not teacher_pass_confirm:
            st.error("All fields are required")
            return False, "All fields are required"

    if teacher_pass != teacher_pass_confirm:
        st.error("Passwords do not match")
        return False, "Passwords do not match"
    
    if check_teacher_exists(teacher_username):
        st.error("Username already exists")
        return False, "Username already exists"
    
    try:
        create_teacher(teacher_username, teacher_pass, teacher_name)
        st.success("Registration successful! Please login.")
        import time
        time.sleep(2)
        st.session_state.teacher_login_type = 'login'
        st.rerun()
        return True, "Registration successful"
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return False, f"An error occurred: {str(e)}"
        

def teacher_screen_register():

    st.markdown("""
    <div style="text-align: center; margin-top: 10px; margin-bottom: 20px;">
         <h2 style="color: #333;">Teacher Registration</h2>
    </div>
    """, unsafe_allow_html=True)   


    col1, col2, col3 = st.columns([1, 2, 1]) 
    with col2:
        username = st.text_input("Choose Username", key="reg_username")
        name = st.text_input("Full Name", key="reg_name")
        password = st.text_input("Create Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm_password")
        
        if st.button("Register", type="primary", use_container_width=True):
            success, message = register_teacher(teacher_username=username, teacher_pass=password, teacher_name=name, teacher_pass_confirm=confirm_password)


        if st.button("Already have an account? Login here", type="tertiary", key="to_login"):
            st.session_state.teacher_login_type = 'login'
            st.rerun()