# 🤖 Gemini AI Chat Application

A powerful, feature-rich chat application built with Streamlit and Google's Gemini AI. This application provides an interactive chat interface with conversation memory, model selection, and customizable settings.

![Gemini AI Chat](https://img.shields.io/badge/Powered%20by-Gemini%20AI-blue)
![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-red)
![Python](https://img.shields.io/badge/Python-3.13%2B-green)

## ✨ Features

### 💬 Chat Interface
- Real-time chat with Gemini AI models
- Conversation memory that persists across sessions
- Timestamps for each message
- Beautiful, modern UI design

### 🤖 Model Selection
Choose from multiple Gemini models:
- `gemini-2.5-flash` - Latest with improved capabilities (default)
- `gemini-2.0-flash` - Fast and efficient
- `gemini-1.5-flash` - Stable and reliable
- `gemini-1.5-flash-8b` - Lightweight, faster responses
- `gemini-1.5-pro` - Most capable, best for complex tasks

### ⚙️ Customizable Settings
- **API Key Management**: Securely store and update your Gemini API key
- **Temperature Control**: Adjust creativity (0.0 - 2.0)
- **Max Output Tokens**: Control response length (256 - 8192)
- **Top P & Top K**: Fine-tune response generation
- **System Instructions**: Customize AI personality and behavior

### 📜 Chat History Management
- View conversation statistics
- Export chat history as JSON or plain text
- Clear chat history with one click
- Browse all past conversations

### 💾 Persistence
- Settings are saved between sessions
- Chat history is automatically saved
- Continue conversations after app restart

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- A Google Gemini API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd problem-solving
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Get your Gemini API key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Copy the key for later use

### Running the Application

```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`.

## 📖 Usage Guide

### First Time Setup

1. When you first open the app, you'll see a warning about the API key
2. Click **"Go to Settings"** or navigate to ⚙️ **Settings** in the sidebar
3. Enter your Gemini API key in the **API Configuration** section
4. Choose your preferred model from the dropdown
5. Adjust other settings as needed
6. Click **"💾 Save Settings"**

### Chatting with the AI

1. Navigate to 💬 **Chat** in the sidebar
2. Type your message in the input field at the bottom
3. Press Enter or click send
4. The AI will respond based on your selected model and settings
5. Conversation history is automatically saved

### Managing Chat History

1. Navigate to 📜 **History** in the sidebar
2. View statistics about your conversations
3. Export your chat as JSON or text file
4. Clear all history if needed

### Quick Actions

- **New Chat**: Click "🔄 New Chat" in the sidebar to start fresh
- **Switch Models**: Go to Settings and change the model at any time
- **Adjust Creativity**: Change the temperature for more/less creative responses

## 🔧 Configuration Options

| Setting | Description | Range |
|---------|-------------|-------|
| Temperature | Controls randomness/creativity | 0.0 - 2.0 |
| Max Output Tokens | Maximum response length | 256 - 8192 |
| Top P | Nucleus sampling threshold | 0.0 - 1.0 |
| Top K | Number of top tokens to consider | 1 - 100 |
| System Instruction | AI personality/behavior prompt | Free text |

## 📁 Project Structure

```
problem-solving/
├── main.py                      # Application entry point
├── config.py                    # Configuration constants
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── .gitignore                   # Git ignore rules
├── chat_settings.json           # Saved settings (auto-generated)
├── chat_history.json            # Saved chat history (auto-generated)
├── utils/
│   ├── __init__.py
│   └── storage.py               # File storage utilities
├── services/
│   ├── __init__.py
│   └── gemini_service.py        # Gemini AI service
└── components/
    ├── __init__.py
    ├── sidebar.py               # Sidebar component
    ├── chat_page.py             # Chat page component
    ├── settings_page.py         # Settings page component
    └── history_page.py          # History page component
```

## 🛡️ Security Notes

- Your API key is stored locally in `chat_settings.json`
- The settings file is included in `.gitignore` to prevent accidental commits
- Never share your API key or commit it to version control
- Consider using environment variables for production deployments

## 🐛 Troubleshooting

### "Unable to import 'streamlit'" error
```bash
pip install streamlit
```

### "Unable to import 'google.genai'" error
```bash
pip install google-genai
```

### API Key Issues
- Ensure your API key is valid and active
- Check that you have sufficient quota
- Verify the key was saved correctly in Settings

### Model Not Working
- Some models may be region-restricted
- Try switching to a different model
- Check the Google AI Studio for model availability

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📞 Support

If you encounter any issues:
1. Check the Troubleshooting section above
2. Verify your API key is valid
3. Ensure all dependencies are installed
4. Check the console for error messages

---

Made with ❤️ using Streamlit & Gemini AI
