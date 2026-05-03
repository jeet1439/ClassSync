import streamlit as st
from src.ui.base_layout import style_base_layout, style_background_dashboard
from src.database.db import check_teacher_exists, create_teacher, teachers_login
from PIL import Image
import numpy as np

def student_screen():
    style_base_layout()
    style_background_dashboard()
    
    st.header("Welcome to the Student Dashboard!")
    st.space()
   
    st.title("Login using face Id") 
    
    photo_source = st.camera_input("Please take a picture to mark your attendance", key="student_camera")
    
    if photo_source:
        np.array(Image.open(photo_source))