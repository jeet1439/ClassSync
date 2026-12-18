from pathlib import Path

import streamlit as st
from src.ui.base_layout import style_home_layout


ASSETS_DIR = Path(__file__).resolve().parents[1] / "assets"


def home_screen():
    style_home_layout()
    st.markdown(
        """
        <div class="home-intro">
            <h1>Attendance, with ClassSync</h1>
            <p>Choose your portal to get started.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    teacher_col, student_col = st.columns(2, gap="large")

    with teacher_col:
        with st.container(border=True):
            st.image(str(ASSETS_DIR / "teacher.png"), use_container_width=True)
            st.markdown('<div class="portal-title">Teacher portal</div>', unsafe_allow_html=True)
            st.markdown('<p class="portal-copy">Manage classes and attendance.</p>', unsafe_allow_html=True)
            if st.button("Continue as teacher", key="teacher_portal", use_container_width=True):
                st.session_state["login_type"] = "teacher"
                st.rerun()

    with student_col:
        with st.container(border=True):
            st.image(str(ASSETS_DIR / "student.png"), use_container_width=True)
            st.markdown('<div class="portal-title">Student portal</div>', unsafe_allow_html=True)
            st.markdown('<p class="portal-copy">View your attendance and class details.</p>', unsafe_allow_html=True)
            if st.button("Continue as student", key="student_portal", use_container_width=True):
                st.session_state["login_type"] = "student"
                st.rerun()
