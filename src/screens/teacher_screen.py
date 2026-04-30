import streamlit as st
from src.ui.base_layout import style_base_layout, style_background_dashboard

def teacher_screen():
    style_background_dashboard() 
    style_base_layout()    
    
    if 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type == 'login':
        teacher_screen_login()
    elif st.session_state.teacher_login_type == 'register':
        teacher_screen_register()



def teacher_screen_login():   

    st.markdown("""
    <div style="text-align: center; margin-top: 10px; margin-bottom: 20px;">
        <h2 style="color: #333;">Teacher Login</h2>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1]) 
    with col2:
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
    
        st.button("Login", type="primary", use_container_width=True)
        
        if st.button("Don't have an account? Register here", type="tertiary", key="to_register"):
            st.session_state.teacher_login_type = 'register'
            st.rerun()


def teacher_screen_register():

    st.markdown("""
    <div style="text-align: center; margin-top: 10px; margin-bottom: 20px;">
         <h2 style="color: #333;">Teacher Registration</h2>
    </div>
    """, unsafe_allow_html=True)   


    col1, col2, col3 = st.columns([1, 2, 1]) 
    with col2:
        username = st.text_input("Choose Username", key="reg_username")
        password = st.text_input("Create Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm_password")
        st.button("Register", type="primary", use_container_width=True)

        if st.button("Already have an account? Login here", type="tertiary", key="to_login"):
            st.session_state.teacher_login_type = 'login'
            st.rerun()