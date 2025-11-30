"""Settings page component."""

import streamlit as st

from config import AVAILABLE_MODELS, MODEL_INFO, DEFAULT_SETTINGS
from utils.storage import save_settings


def render_settings_page() -> None:
    """Render the settings page."""
    st.markdown(
        '<div class="main-header"><h1>⚙️ Settings</h1></div>',
        unsafe_allow_html=True
    )
    
    settings = st.session_state.settings
    
    # API Key Section
    new_api_key = _render_api_section(settings)
    
    st.divider()
    
    # Model Settings Section
    selected_model, temperature, max_tokens, top_p, top_k = _render_model_section(settings)
    
    st.divider()
    
    # System Instruction Section
    system_instruction = _render_system_instruction_section(settings)
    
    st.divider()
    
    # Save Button
    _render_save_button(
        new_api_key, selected_model, temperature,
        max_tokens, top_p, top_k, system_instruction
    )
    
    # Model Information
    _render_model_info(selected_model)


def _render_api_section(settings: dict) -> str:
    """Render the API configuration section.
    
    Args:
        settings: Current settings
        
    Returns:
        New API key value
    """
    st.subheader("🔑 API Configuration")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        new_api_key = st.text_input(
            "Gemini API Key",
            value=settings.get("api_key", ""),
            type="password",
            help="Get your API key from https://aistudio.google.com/apikey"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔗 Get API Key", use_container_width=True):
            st.markdown("[Click here to get your API key](https://aistudio.google.com/apikey)")
    
    return new_api_key


def _render_model_section(settings: dict) -> tuple:
    """Render the model settings section.
    
    Args:
        settings: Current settings
        
    Returns:
        Tuple of (model, temperature, max_tokens, top_p, top_k)
    """
    st.subheader("🤖 Model Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        current_model = settings.get("selected_model", "gemini-2.5-flash")
        model_index = (
            AVAILABLE_MODELS.index(current_model)
            if current_model in AVAILABLE_MODELS
            else 0
        )
        
        selected_model = st.selectbox(
            "Select Model",
            options=AVAILABLE_MODELS,
            index=model_index,
            help="Choose the Gemini model to use for chat"
        )
        
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=float(settings.get("temperature", 0.7)),
            step=0.1,
            help="Controls randomness. Higher = more creative, Lower = more focused"
        )
    
    with col2:
        max_tokens = st.slider(
            "Max Output Tokens",
            min_value=256,
            max_value=8192,
            value=int(settings.get("max_output_tokens", 2048)),
            step=256,
            help="Maximum length of the response"
        )
        
        top_p = st.slider(
            "Top P",
            min_value=0.0,
            max_value=1.0,
            value=float(settings.get("top_p", 0.95)),
            step=0.05,
            help="Nucleus sampling threshold"
        )
    
    top_k = st.slider(
        "Top K",
        min_value=1,
        max_value=100,
        value=int(settings.get("top_k", 40)),
        step=1,
        help="Number of top tokens to consider"
    )
    
    return selected_model, temperature, max_tokens, top_p, top_k


def _render_system_instruction_section(settings: dict) -> str:
    """Render the system instruction section.
    
    Args:
        settings: Current settings
        
    Returns:
        System instruction text
    """
    st.subheader("📝 System Instruction")
    
    return st.text_area(
        "System Instruction",
        value=settings.get("system_instruction", DEFAULT_SETTINGS["system_instruction"]),
        height=100,
        help="Set the AI's personality and behavior"
    )


def _render_save_button(
    api_key: str,
    model: str,
    temperature: float,
    max_tokens: int,
    top_p: float,
    top_k: int,
    system_instruction: str
) -> None:
    """Render the save button and handle saving.
    
    Args:
        api_key: API key
        model: Selected model
        temperature: Temperature value
        max_tokens: Max output tokens
        top_p: Top P value
        top_k: Top K value
        system_instruction: System instruction text
    """
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col2:
        if st.button("💾 Save Settings", use_container_width=True, type="primary"):
            new_settings = {
                "api_key": api_key,
                "selected_model": model,
                "temperature": temperature,
                "max_output_tokens": max_tokens,
                "top_p": top_p,
                "top_k": top_k,
                "system_instruction": system_instruction,
            }
            
            st.session_state.settings = new_settings
            
            if save_settings(new_settings):
                st.session_state.api_configured = bool(api_key)
                st.session_state.chat_session = None
                st.success("✅ Settings saved successfully!")
                st.rerun()
            else:
                st.error("Failed to save settings")


def _render_model_info(selected_model: str) -> None:
    """Render model information section.
    
    Args:
        selected_model: Currently selected model
    """
    st.divider()
    st.subheader("ℹ️ Model Information")
    
    description = MODEL_INFO.get(selected_model, "No description available")
    st.info(f"**{selected_model}**: {description}")
