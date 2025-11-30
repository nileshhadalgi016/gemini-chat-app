import streamlit as st
import google.generativeai as genai
from datetime import datetime
import json
import os

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chat",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .stChat message {
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
    }
    .main-header {
        text-align: center;
        padding: 20px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    .sidebar-header {
        font-size: 1.2em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .chat-stats {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Available Gemini models
AVAILABLE_MODELS = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-8b",
    "gemini-1.5-pro",
    "gemini-1.0-pro",
    "gemini-2.0-flash-exp",
    "gemini-2.5-flash",
]

# Default settings
DEFAULT_SETTINGS = {
    "api_key": "",
    "selected_model": "gemini-1.5-flash",
    "temperature": 0.7,
    "max_output_tokens": 2048,
    "top_p": 0.95,
    "top_k": 40,
    "system_instruction": "You are a helpful, harmless, and honest AI assistant.",
}

# File paths for persistence
SETTINGS_FILE = "chat_settings.json"
CHAT_HISTORY_FILE = "chat_history.json"


def load_settings():
    """Load settings from file or return defaults."""
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r") as f:
                saved_settings = json.load(f)
                # Merge with defaults to handle new settings
                return {**DEFAULT_SETTINGS, **saved_settings}
        except Exception:
            return DEFAULT_SETTINGS.copy()
    return DEFAULT_SETTINGS.copy()


def save_settings(settings):
    """Save settings to file."""
    try:
        with open(SETTINGS_FILE, "w") as f:
            json.dump(settings, f, indent=2)
        return True
    except Exception as e:
        st.error(f"Failed to save settings: {e}")
        return False


def load_chat_history():
    """Load chat history from file."""
    if os.path.exists(CHAT_HISTORY_FILE):
        try:
            with open(CHAT_HISTORY_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def save_chat_history(history):
    """Save chat history to file."""
    try:
        with open(CHAT_HISTORY_FILE, "w") as f:
            json.dump(history, f, indent=2)
    except Exception as e:
        st.error(f"Failed to save chat history: {e}")


def initialize_session_state():
    """Initialize session state variables."""
    if "settings" not in st.session_state:
        st.session_state.settings = load_settings()
    
    if "messages" not in st.session_state:
        st.session_state.messages = load_chat_history()
    
    if "chat_session" not in st.session_state:
        st.session_state.chat_session = None
    
    if "current_page" not in st.session_state:
        st.session_state.current_page = "Chat"
    
    if "api_configured" not in st.session_state:
        st.session_state.api_configured = bool(st.session_state.settings.get("api_key"))


def configure_genai():
    """Configure the Gemini API with the stored API key."""
    api_key = st.session_state.settings.get("api_key", "")
    if api_key:
        try:
            genai.configure(api_key=api_key)
            return True
        except Exception as e:
            st.error(f"Failed to configure API: {e}")
            return False
    return False


def get_chat_model():
    """Get the configured chat model."""
    settings = st.session_state.settings
    
    generation_config = genai.GenerationConfig(
        temperature=settings.get("temperature", 0.7),
        max_output_tokens=settings.get("max_output_tokens", 2048),
        top_p=settings.get("top_p", 0.95),
        top_k=settings.get("top_k", 40),
    )
    
    system_instruction = settings.get("system_instruction", "")
    
    model = genai.GenerativeModel(
        model_name=settings.get("selected_model", "gemini-1.5-flash"),
        generation_config=generation_config,
        system_instruction=system_instruction if system_instruction else None,
    )
    
    return model


def create_chat_session():
    """Create a new chat session with history."""
    model = get_chat_model()
    
    # Convert message history to the format expected by Gemini
    history = []
    for msg in st.session_state.messages:
        role = "user" if msg["role"] == "user" else "model"
        history.append({
            "role": role,
            "parts": [msg["content"]]
        })
    
    chat = model.start_chat(history=history)
    return chat


def render_settings_page():
    """Render the settings page."""
    st.markdown('<div class="main-header"><h1>⚙️ Settings</h1></div>', unsafe_allow_html=True)
    
    settings = st.session_state.settings
    
    # API Key Section
    st.subheader("🔑 API Configuration")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        new_api_key = st.text_input(
            "Gemini API Key",
            value=settings.get("api_key", ""),
            type="password",
            help="Get your API key from https://makersuite.google.com/app/apikey"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔗 Get API Key", use_container_width=True):
            st.markdown("[Click here to get your API key](https://makersuite.google.com/app/apikey)")
    
    st.divider()
    
    # Model Selection Section
    st.subheader("🤖 Model Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_model = st.selectbox(
            "Select Model",
            options=AVAILABLE_MODELS,
            index=AVAILABLE_MODELS.index(settings.get("selected_model", "gemini-1.5-flash")) 
                if settings.get("selected_model") in AVAILABLE_MODELS else 0,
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
    
    st.divider()
    
    # System Instruction Section
    st.subheader("📝 System Instruction")
    system_instruction = st.text_area(
        "System Instruction",
        value=settings.get("system_instruction", DEFAULT_SETTINGS["system_instruction"]),
        height=100,
        help="Set the AI's personality and behavior"
    )
    
    st.divider()
    
    # Save Button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("💾 Save Settings", use_container_width=True, type="primary"):
            new_settings = {
                "api_key": new_api_key,
                "selected_model": selected_model,
                "temperature": temperature,
                "max_output_tokens": max_tokens,
                "top_p": top_p,
                "top_k": top_k,
                "system_instruction": system_instruction,
            }
            st.session_state.settings = new_settings
            if save_settings(new_settings):
                st.session_state.api_configured = bool(new_api_key)
                st.session_state.chat_session = None  # Reset chat session
                st.success("✅ Settings saved successfully!")
                st.rerun()
    
    # Display current model info
    st.divider()
    st.subheader("ℹ️ Model Information")
    model_info = {
        "gemini-1.5-flash": "Fast and efficient, great for most tasks",
        "gemini-1.5-flash-8b": "Lightweight version, faster responses",
        "gemini-1.5-pro": "Most capable, best for complex tasks",
        "gemini-1.0-pro": "Previous generation, stable performance",
        "gemini-2.0-flash-exp": "Experimental, latest features",
        "gemini-2.5-flash": "Latest flash model with improved capabilities",
    }
    st.info(f"**{selected_model}**: {model_info.get(selected_model, 'No description available')}")


def render_chat_page():
    """Render the main chat page."""
    st.markdown('<div class="main-header"><h1>🤖 Gemini AI Chat</h1></div>', unsafe_allow_html=True)
    
    # Check if API is configured
    if not st.session_state.api_configured or not st.session_state.settings.get("api_key"):
        st.warning("⚠️ Please configure your API key in the Settings page to start chatting.")
        if st.button("Go to Settings"):
            st.session_state.current_page = "Settings"
            st.rerun()
        return
    
    # Configure API
    if not configure_genai():
        st.error("Failed to configure API. Please check your API key.")
        return
    
    # Display current model
    current_model = st.session_state.settings.get("selected_model", "gemini-1.5-flash")
    st.caption(f"Using model: **{current_model}**")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "timestamp" in message:
                st.caption(f"_{message['timestamp']}_")
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message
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
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    # Create or get chat session
                    chat = create_chat_session()
                    
                    # Generate response
                    response = chat.send_message(prompt)
                    assistant_response = response.text
                    
                    response_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    st.markdown(assistant_response)
                    st.caption(f"_{response_timestamp}_")
                    
                    # Add assistant message
                    assistant_message = {
                        "role": "assistant",
                        "content": assistant_response,
                        "timestamp": response_timestamp
                    }
                    st.session_state.messages.append(assistant_message)
                    
                    # Save chat history
                    save_chat_history(st.session_state.messages)
                    
                except Exception as e:
                    st.error(f"Error generating response: {str(e)}")


def render_history_page():
    """Render the chat history management page."""
    st.markdown('<div class="main-header"><h1>📜 Chat History</h1></div>', unsafe_allow_html=True)
    
    if not st.session_state.messages:
        st.info("No chat history yet. Start a conversation!")
        return
    
    # Statistics
    st.subheader("📊 Chat Statistics")
    col1, col2, col3 = st.columns(3)
    
    user_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
    assistant_messages = len([m for m in st.session_state.messages if m["role"] == "assistant"])
    
    with col1:
        st.metric("Total Messages", len(st.session_state.messages))
    with col2:
        st.metric("Your Messages", user_messages)
    with col3:
        st.metric("AI Responses", assistant_messages)
    
    st.divider()
    
    # Export options
    st.subheader("📥 Export Chat")
    col1, col2 = st.columns(2)
    
    with col1:
        # Export as JSON
        chat_json = json.dumps(st.session_state.messages, indent=2)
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
            for msg in st.session_state.messages
        ])
        st.download_button(
            label="📝 Download as Text",
            data=chat_text,
            file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    st.divider()
    
    # Clear history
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
    
    st.divider()
    
    # Display history
    st.subheader("💬 Conversation Log")
    for i, msg in enumerate(st.session_state.messages):
        with st.expander(f"{msg['role'].upper()} - {msg.get('timestamp', 'N/A')}", expanded=False):
            st.markdown(msg["content"])


def main():
    """Main application entry point."""
    initialize_session_state()
    
    # Sidebar navigation
    with st.sidebar:
        st.markdown("## 🚀 Navigation")
        
        # Navigation buttons
        if st.button("💬 Chat", use_container_width=True, 
                     type="primary" if st.session_state.current_page == "Chat" else "secondary"):
            st.session_state.current_page = "Chat"
            st.rerun()
        
        if st.button("⚙️ Settings", use_container_width=True,
                     type="primary" if st.session_state.current_page == "Settings" else "secondary"):
            st.session_state.current_page = "Settings"
            st.rerun()
        
        if st.button("📜 History", use_container_width=True,
                     type="primary" if st.session_state.current_page == "History" else "secondary"):
            st.session_state.current_page = "History"
            st.rerun()
        
        st.divider()
        
        # Quick settings display
        st.markdown("### ⚡ Quick Info")
        settings = st.session_state.settings
        
        # API Status
        api_status = "✅ Connected" if st.session_state.api_configured else "❌ Not Configured"
        st.markdown(f"**API Status:** {api_status}")
        
        # Current model
        st.markdown(f"**Model:** {settings.get('selected_model', 'Not set')}")
        
        # Temperature
        st.markdown(f"**Temperature:** {settings.get('temperature', 0.7)}")
        
        st.divider()
        
        # Quick actions
        st.markdown("### 🔧 Quick Actions")
        
        if st.button("🔄 New Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.chat_session = None
            save_chat_history([])
            st.success("Started a new chat!")
            st.rerun()
        
        st.divider()
        
        # Footer
        st.markdown("---")
        st.markdown("Made with ❤️ using Streamlit & Gemini AI")
        st.markdown("v1.0.0")
    
    # Render current page
    if st.session_state.current_page == "Chat":
        render_chat_page()
    elif st.session_state.current_page == "Settings":
        render_settings_page()
    elif st.session_state.current_page == "History":
        render_history_page()


if __name__ == "__main__":
    main()