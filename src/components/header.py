import streamlit as st

def header_home():
    st.markdown("""
        <div style="
            background: linear-gradient(90deg, #4facfe, #00f2fe);
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            color: white;
            font-size: 28px;
            font-weight: bold;
            letter-spacing: 1px;
        ">
            Smart Attendance System
        </div>
        <br>
    """, unsafe_allow_html=True)
