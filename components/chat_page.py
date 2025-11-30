"""Chat page component."""

import streamlit as st
from datetime import datetime

from services.gemini_service import GeminiService
from utils.storage import save_chat_history


def render_chat_page() -> None:
    """Render the main chat page."""
    st.markdown(
        '<div class="main-header"><h1>🤖 Gemini AI Chat</h1></div>',
        unsafe_allow_html=True
    )
    
    settings = st.session_state.settings
    
    # Check if API is configured
    if not _check_api_configuration():
        return
    
    # Initialize Gemini service
    try:
        service = GeminiService(settings.get("api_key", ""))
    except Exception as e:
        st.error(f"Failed to initialize AI service: {e}")
        return
    
    # Display current model
    current_model = settings.get("selected_model", "gemini-2.5-flash")
    st.caption(f"Using model: **{current_model}**")
    
    # Display chat messages
    _display_chat_messages()
    
    # Handle user input
    _handle_user_input(service, settings)


def _check_api_configuration() -> bool:
    """Check if API is configured and show warning if not.
    
    Returns:
        True if API is configured, False otherwise
    """
    api_configured = st.session_state.get("api_configured", False)
    api_key = st.session_state.settings.get("api_key", "")
    
    if not api_configured or not api_key:
        st.warning("⚠️ Please configure your API key in the Settings page to start chatting.")
        if st.button("Go to Settings"):
            st.session_state.current_page = "Settings"
            st.rerun()
        return False
    return True


def _display_chat_messages() -> None:
    """Display all chat messages."""
    messages = st.session_state.get("messages", [])
    
    for message in messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "timestamp" in message:
                st.caption(f"_{message['timestamp']}_")


def _handle_user_input(service: GeminiService, settings: dict) -> None:
    """Handle user input and generate response.
    
    Args:
        service: Gemini service instance
        settings: Current settings
    """
    if prompt := st.chat_input("Type your message here..."):
        # Add and display user message
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user_message = {
            "role": "user",
            "content": prompt,
            "timestamp": timestamp
        }
        st.session_state.messages.append(user_message)
        
        with st.chat_message("user"):
            st.markdown(prompt)
            st.caption(f"_{timestamp}_")
        
        # Generate and display response
        _generate_response(service, settings, prompt)


def _generate_response(service: GeminiService, settings: dict, prompt: str) -> None:
    """Generate AI response and display it.
    
    Args:
        service: Gemini service instance
        settings: Current settings
        prompt: User's prompt
    """
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response_text = service.generate_response(
                    prompt=prompt,
                    chat_history=st.session_state.messages[:-1],  # Exclude the just-added message
                    model=settings.get("selected_model", "gemini-2.5-flash"),
                    temperature=settings.get("temperature", 0.7),
                    max_output_tokens=settings.get("max_output_tokens", 2048),
                    top_p=settings.get("top_p", 0.95),
                    top_k=settings.get("top_k", 40),
                    system_instruction=settings.get("system_instruction"),
                )
                
                response_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.markdown(response_text)
                st.caption(f"_{response_timestamp}_")
                
                # Add assistant message to history
                assistant_message = {
                    "role": "assistant",
                    "content": response_text,
                    "timestamp": response_timestamp
                }
                st.session_state.messages.append(assistant_message)
                
                # Save chat history
                save_chat_history(st.session_state.messages)
                
            except Exception as e:
                st.error(f"Error generating response: {str(e)}")
