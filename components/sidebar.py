"""Sidebar component for navigation and quick actions."""

import streamlit as st
from utils.storage import save_chat_history


def render_sidebar() -> str:
    """Render the sidebar navigation and return the current page.
    
    Returns:
        Current page name
    """
    with st.sidebar:
        st.markdown("## 🚀 Navigation")
        
        # Navigation buttons
        current_page = st.session_state.get("current_page", "Chat")
        
        if st.button(
            "💬 Chat",
            use_container_width=True,
            type="primary" if current_page == "Chat" else "secondary"
        ):
            st.session_state.current_page = "Chat"
            st.rerun()
        
        if st.button(
            "⚙️ Settings",
            use_container_width=True,
            type="primary" if current_page == "Settings" else "secondary"
        ):
            st.session_state.current_page = "Settings"
            st.rerun()
        
        if st.button(
            "📜 History",
            use_container_width=True,
            type="primary" if current_page == "History" else "secondary"
        ):
            st.session_state.current_page = "History"
            st.rerun()
        
        st.divider()
        
        # Quick info section
        _render_quick_info()
        
        st.divider()
        
        # Quick actions
        _render_quick_actions()
        
        st.divider()
        
        # Footer
        _render_footer()
    
    return st.session_state.get("current_page", "Chat")


def _render_quick_info() -> None:
    """Render the quick info section in the sidebar."""
    st.markdown("### ⚡ Quick Info")
    settings = st.session_state.get("settings", {})
    
    # API Status
    api_configured = st.session_state.get("api_configured", False)
    api_status = "✅ Connected" if api_configured else "❌ Not Configured"
    st.markdown(f"**API Status:** {api_status}")
    
    # Current model
    st.markdown(f"**Model:** {settings.get('selected_model', 'Not set')}")
    
    # Temperature
    st.markdown(f"**Temperature:** {settings.get('temperature', 0.7)}")


def _render_quick_actions() -> None:
    """Render the quick actions section in the sidebar."""
    st.markdown("### 🔧 Quick Actions")
    
    if st.button("🔄 New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_session = None
        save_chat_history([])
        st.success("Started a new chat!")
        st.rerun()


def _render_footer() -> None:
    """Render the footer in the sidebar."""
    st.markdown("---")
    st.markdown("Made with ❤️ using Streamlit & Gemini AI")
    st.markdown("v1.0.0")
