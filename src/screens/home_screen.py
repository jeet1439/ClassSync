import streamlit as st
from src.components.header import header_home
from src.ui.base_layout import style_background_home, style_background_home, style_base_layout



def home_screen():
    header_home()
    style_base_layout()
    style_background_home()
    st.markdown("""
        <h2 style='text-align: center; color: #333;'>Welcome</h2>
        <p style='text-align: center; color: #666; font-size: 16px;'>
            Please select your login type
        </p>
        <br>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        if st.button("Teacher Portal", use_container_width=True):
            st.session_state['login_type'] = 'teacher'
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        if st.button("Student Portal", use_container_width=True):
            st.session_state['login_type'] = 'student'
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)