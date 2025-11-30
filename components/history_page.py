"""Chat history page component."""

import streamlit as st
import json
from datetime import datetime

from utils.storage import save_chat_history


def render_history_page() -> None:
    """Render the chat history management page."""
    st.markdown(
        '<div class="main-header"><h1>📜 Chat History</h1></div>',
        unsafe_allow_html=True
    )
    
    messages = st.session_state.get("messages", [])
    
    if not messages:
        st.info("No chat history yet. Start a conversation!")
        return
    
    # Statistics
    _render_statistics(messages)
    
    st.divider()
    
    # Export options
    _render_export_options(messages)
    
    st.divider()
    
    # Clear history
    _render_clear_history()
    
    st.divider()
    
    # Conversation log
    _render_conversation_log(messages)


def _render_statistics(messages: list) -> None:
    """Render chat statistics.
    
    Args:
        messages: List of chat messages
    """
    st.subheader("📊 Chat Statistics")
    
    col1, col2, col3 = st.columns(3)
    
    user_messages = len([m for m in messages if m["role"] == "user"])
    assistant_messages = len([m for m in messages if m["role"] == "assistant"])
    
    with col1:
        st.metric("Total Messages", len(messages))
    with col2:
        st.metric("Your Messages", user_messages)
    with col3:
        st.metric("AI Responses", assistant_messages)


def _render_export_options(messages: list) -> None:
    """Render export options.
    
    Args:
        messages: List of chat messages
    """
    st.subheader("📥 Export Chat")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Export as JSON
        chat_json = json.dumps(messages, indent=2, ensure_ascii=False)
        st.download_button(
            label="📄 Download as JSON",
            data=chat_json,
            file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )
    
    with col2:
        # Export as text
        chat_text = "\n\n".join([
            f"[{msg.get('timestamp', 'N/A')}] {msg['role'].upper()}:\n{msg['content']}"
            for msg in messages
        ])
        st.download_button(
            label="📝 Download as Text",
            data=chat_text,
            file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )


def _render_clear_history() -> None:
    """Render clear history section."""
    st.subheader("🗑️ Clear History")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.warning("This action cannot be undone!")
    with col2:
        if st.button("Clear All", type="primary", use_container_width=True):
            st.session_state.messages = []
            st.session_state.chat_session = None
            save_chat_history([])
            st.success("Chat history cleared!")
            st.rerun()


def _render_conversation_log(messages: list) -> None:
    """Render the conversation log.
    
    Args:
        messages: List of chat messages
    """
    st.subheader("💬 Conversation Log")
    
    for msg in messages:
        with st.expander(
            f"{msg['role'].upper()} - {msg.get('timestamp', 'N/A')}",
            expanded=False
        ):
            st.markdown(msg["content"])
