"""Configuration constants and default settings."""

# Available Gemini models
AVAILABLE_MODELS = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-1.5-flash-8b",
    "gemini-1.5-pro",
]

# Model descriptions for UI
MODEL_INFO = {
    "gemini-2.5-flash": "Latest flash model with improved capabilities",
    "gemini-2.0-flash": "Fast and versatile model",
    "gemini-1.5-flash": "Fast and efficient, great for most tasks",
    "gemini-1.5-flash-8b": "Lightweight version, faster responses",
    "gemini-1.5-pro": "Most capable, best for complex tasks",
}

# Default settings
DEFAULT_SETTINGS = {
    "api_key": "",
    "selected_model": "gemini-2.5-flash",
    "temperature": 0.7,
    "max_output_tokens": 2048,
    "top_p": 0.95,
    "top_k": 40,
    "system_instruction": "You are a helpful, harmless, and honest AI assistant.",
}

# File paths
SETTINGS_FILE = "chat_settings.json"
CHAT_HISTORY_FILE = "chat_history.json"

# UI Configuration
PAGE_CONFIG = {
    "page_title": "Gemini AI Chat",
    "page_icon": "🤖",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# Custom CSS
CUSTOM_CSS = """
<style>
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
"""
