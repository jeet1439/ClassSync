import streamlit as st

def header_home():
    st.header('ClassSync')


def header_dashboard(title="Teacher Portal"):
    st.title(title)


def portal_navbar(title, action_label, action_key="portal_nav_action"):
    """Render a compact shared header for student and teacher portal screens."""
    with st.container(key="portal-navbar"):
        title_col, action_col = st.columns([3, 1], vertical_alignment="center", gap="medium")
        with title_col:
            header_dashboard(title)
        with action_col:
            return st.button(
                action_label,
                type="secondary",
                key=action_key,
                width="stretch",
            )
