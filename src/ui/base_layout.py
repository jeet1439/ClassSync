import streamlit as st


def style_home_layout():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

            #MainMenu, footer, header { visibility: hidden; }
            .stApp {
                background: #f7f8fc;
                color: #172033;
                font-family: 'DM Sans', sans-serif;
            }
            .block-container {
                max-width: 1000px;
                padding: 1.25rem 2rem 4rem;
            }
            .home-brand {
                color: #3157d5;
                font-size: .9rem;
                font-weight: 700;
                letter-spacing: .12em;
                text-transform: uppercase;
                margin-bottom: 3.5rem;
            }
            .home-intro { text-align: center; margin-bottom: 2.6rem; }
            .home-intro h1 {
                color: #172033;
                font-family: 'DM Sans', sans-serif;
                font-size: clamp(2.1rem, 5vw, 3.2rem);
                font-weight: 700;
                letter-spacing: -.055em;
                line-height: 1.12;
                margin: 0 0 .8rem;
            }
            .home-intro p { color: #707b91; font-size: 1.05rem; margin: 0; }
            [data-testid="stVerticalBlockBorderWrapper"] {
                background: #fff;
                border: 1px solid #e8ebf2;
                border-radius: 22px;
                box-shadow: 0 12px 36px rgba(28, 44, 86, .06);
                transition: transform .2s ease, box-shadow .2s ease;
            }
            [data-testid="stVerticalBlockBorderWrapper"]:hover {
                transform: translateY(-4px);
                box-shadow: 0 18px 42px rgba(28, 44, 86, .11);
            }
            [data-testid="stImage"] { text-align: center; }
            [data-testid="stImage"] img { max-height: 190px; object-fit: contain; }
            .portal-title {
                color: #172033;
                font-size: 1.35rem;
                font-weight: 700;
                letter-spacing: -.025em;
                margin: .4rem 0 .3rem;
                text-align: center;
            }
            .portal-copy { color: #7b8497; font-size: .94rem; text-align: center; margin: 0 0 1.1rem; }
            div.stButton > button {
                background: #3157d5;
                border: 0;
                border-radius: 12px;
                color: #fff;
                font-family: 'DM Sans', sans-serif;
                font-size: .96rem;
                font-weight: 600;
                min-height: 3rem;
                transition: background .15s ease, transform .15s ease;
            }
            div.stButton > button:hover { background: #2448bf; border: 0; color: #fff; transform: translateY(-1px); }
            div.stButton > button:focus { box-shadow: 0 0 0 3px rgba(49, 87, 213, .2); color: #fff; }
            @media (max-width: 640px) {
                .block-container { padding: .75rem 1rem 2rem; }
                .home-brand { margin-bottom: 2.5rem; }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

def style_background_home():
    st.markdown(
        """
        <style>
            .stApp {
                # background-color: #5865F2 !important;
            }
        </style>
        """,
        unsafe_allow_html=True
    )


def style_background_dashboard():
    st.markdown(
        """
        <style>
            /* Streamlit's main content surface can cover the app root. Apply
               the dashboard color to both layers so it stays visible across
               portals and Streamlit layout versions. */
            .stApp,
            [data-testid="stAppViewContainer"],
            [data-testid="stMain"] {
                background: #E0E3FF !important;
            }
        </style>
        """,
        unsafe_allow_html=True
    )

def style_base_layout():
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
            #MainMenu, footer, header {
                visibility: hidden;
            }
            .block-container {
                padding-top: .25rem !important;
            }
            /* Keep portal copy readable when the deployed Streamlit theme differs. */
            .stApp, [data-testid="stAppViewContainer"] {
                color: #172033 !important;
            }
            .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5,
            .stApp [data-testid="stMarkdownContainer"] p,
            .stApp [data-testid="stWidgetLabel"] p,
            .stApp label {
                color: #172033;
            }
            .stApp [data-testid="stCaptionContainer"] p { color: #596579; }
            .stApp [data-testid="stAlert"] p { color: inherit; }
            /* Override dark Streamlit themes for editable text fields. */
            .stApp [data-testid="stTextInput"] input,
            .stApp [data-testid="stTextArea"] textarea,
            .stApp [data-baseweb="input"] input,
            .stApp [data-baseweb="textarea"] textarea {
                background-color: #fff !important;
                color: #172033 !important;
                border-color: #c8cdef !important;
                caret-color: #5865F2;
            }
            .stApp [data-testid="stTextInput"] input::placeholder,
            .stApp [data-testid="stTextArea"] textarea::placeholder,
            .stApp [data-baseweb="input"] input::placeholder,
            .stApp [data-baseweb="textarea"] textarea::placeholder {
                color: #77819a !important;
                opacity: 1;
            }
            .stApp [data-testid="stTextInput"] input:focus,
            .stApp [data-testid="stTextArea"] textarea:focus,
            .stApp [data-baseweb="input"] input:focus,
            .stApp [data-baseweb="textarea"] textarea:focus {
                border-color: #5865F2 !important;
                box-shadow: 0 0 0 1px #5865F2 !important;
            }
            .st-key-portal-navbar {
                position: relative;
                left: 50%;
                transform: translateX(-50%);
                width: calc(100vw - 3rem) !important;
                max-width: none !important;
                min-width: calc(100vw - 3rem) !important;
                flex: 0 0 auto !important;
                height: auto !important;
                min-height: 0 !important;
                background: rgba(255, 255, 255, .82);
                border: 1px solid rgba(88, 101, 242, .12);
                border-radius: 20px;
                box-shadow: 0 8px 28px rgba(31, 41, 85, .08);
                padding: .35rem 1.25rem;
                margin-bottom: 1.75rem;
            }
            .st-key-portal-navbar h1 { color: #172033 !important; }
            .st-key-portal-navbar h1 {
                font-size: clamp(1.65rem, 3vw, 2.35rem) !important;
                line-height: 1.1 !important;
                letter-spacing: -.04em;
                margin: 0 !important;
                transform: translateY(-.7rem);
            }
            .st-key-portal-navbar [data-testid="stButton"] button {
                min-height: 2.8rem;
                white-space: nowrap;
            }
            h1 {
                font-family: 'Outfit', sans-serif !important;
                font-size: 2.6rem !important;
                line-height: 1.2 !important;
                margin-bottom: .75rem !important;
            }
            h2 {
                font-family: 'Outfit', sans-serif !important;
                font-size: 1.65rem !important;
                line-height: 1.3 !important;
                margin-bottom: .5rem !important;
            }
            h3, h4, h5 {
                font-family: 'Outfit';
            }
            @media (max-width: 640px) {
                .st-key-portal-navbar {
                    width: calc(100vw - 1.5rem) !important;
                    min-width: calc(100vw - 1.5rem) !important;
                    padding: .55rem .75rem;
                }
                .st-key-portal-navbar [data-testid="stHorizontalBlock"] { gap: .5rem; }
                .st-key-portal-navbar [data-testid="stButton"] button {
                    padding: 8px 10px !important;
                    font-size: .85rem;
                }
            }
            .stApp button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            .stApp button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #8993F5 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            .stApp button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: #4B5573 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            .stApp button:hover{
                transform: scale(1.03);
                filter: brightness(.94);
            }
        </style>
        """,
        unsafe_allow_html=True
    )
