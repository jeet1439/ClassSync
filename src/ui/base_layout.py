import streamlit as st


def style_base_layout():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Oswald:wght@200..700&display=swap');

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        h1, h2, h3, h4, h5, h6 {
            font-family: 'Oswald', sans-serif !important;
            color: #333;
        }
        button{
            border-radius: 1.5rem !important;
            background-color: #5865F2 !important;
            color: white !important;
            padding: 0.75rem 1.5rem !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            transition: transform 0.2s ease-in-out !important;
            }
        button[kind="secondary"] {
            border-radius: 1.5rem !!important;
            background-color: #EB459E !important;
            color: white !important;
            padding: 0.75rem 1.5rem !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            transition: transform 0.2s ease-in-out !important;
            }
        button[kind="tertiary"] {
            border-radius: 1.5rem !important;
            background-color: black !important;
            color: white !important;
            padding: 0.75rem 1.5rem !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            transition: transform 0.2s ease-in-out !important;
            }
            div.stButton > button:hover {
            transform: scale(1.05) !important;
        }
    </style>
    """, unsafe_allow_html=True)



def style_background_home():
    st.markdown("""
    <style>
       .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%) !important;
            min-height: 100vh;
            }
    </style>
        """
        ,   unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
    <style>
       .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%) !important;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            padding: 20px;
            margin-top: -110px;
            }
            
    </style>
        """
        ,   unsafe_allow_html=True)