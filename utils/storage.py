"""File storage utilities for settings and chat history."""

import json
import os
from typing import Any

from config import DEFAULT_SETTINGS, SETTINGS_FILE, CHAT_HISTORY_FILE


def load_json_file(filepath: str, default: Any = None) -> Any:
    """Load JSON data from a file.
    
    Args:
        filepath: Path to the JSON file
        default: Default value if file doesn't exist or is invalid
        
    Returns:
        Parsed JSON data or default value
    """
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return default
    return default


def save_json_file(filepath: str, data: Any) -> bool:
    """Save data to a JSON file.
    
    Args:
        filepath: Path to the JSON file
        data: Data to save
        
    Returns:
        True if successful, False otherwise
    """
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except IOError:
        return False


def load_settings() -> dict:
    """Load settings from file, merged with defaults.
    
    Returns:
        Settings dictionary
    """
    saved_settings = load_json_file(SETTINGS_FILE, {})
    return {**DEFAULT_SETTINGS, **saved_settings}


def save_settings(settings: dict) -> bool:
    """Save settings to file.
    
    Args:
        settings: Settings dictionary to save
        
    Returns:
        True if successful, False otherwise
    """
    return save_json_file(SETTINGS_FILE, settings)


def load_chat_history() -> list:
    """Load chat history from file.
    
    Returns:
        List of chat messages
    """
    return load_json_file(CHAT_HISTORY_FILE, [])


def save_chat_history(history: list) -> bool:
    """Save chat history to file.
    
    Args:
        history: List of chat messages
        
    Returns:
        True if successful, False otherwise
    """
    return save_json_file(CHAT_HISTORY_FILE, history)


def clear_chat_history() -> bool:
    """Clear all chat history.
    
    Returns:
        True if successful, False otherwise
    """
    return save_chat_history([])
