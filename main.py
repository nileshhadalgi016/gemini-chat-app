"""
Gemini AI Chat Application
A modular Streamlit-based chat application powered by Google's Gemini AI.
"""

import streamlit as st

from config import PAGE_CONFIG, CUSTOM_CSS
from utils.storage import load_settings
from components.sidebar import render_sidebar
from components.chat_page import render_chat_page
from components.settings_page import render_settings_page
from components.history_page import render_history_page


def configure_page() -> None:
    """Configure Streamlit page settings and apply custom CSS."""
    st.set_page_config(**PAGE_CONFIG)
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def initialize_session_state() -> None:
    """Initialize all session state variables."""
    # Always reload settings from file to get latest values
    settings = load_settings()
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "current_page" not in st.session_state:
        st.session_state.current_page = "Chat"
    if "conversation_started" not in st.session_state:
        st.session_state.conversation_started = None
    
    # Always update settings from file
    st.session_state.settings = settings


def main() -> None:
    """Main application entry point."""
    configure_page()
    initialize_session_state()
    
    # Render sidebar and get current page
    current_page = render_sidebar()
    
    # Route to appropriate page
    if current_page == "Chat":
        render_chat_page()
    elif current_page == "Settings":
        render_settings_page()
    elif current_page == "History":
        render_history_page()


if __name__ == "__main__":
    main()
