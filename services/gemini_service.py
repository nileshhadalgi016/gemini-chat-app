"""Gemini AI service for chat functionality."""

from google import genai
from google.genai import types
from typing import Optional


class GeminiService:
    """Service class for interacting with Gemini AI."""
    
    def __init__(self, api_key: str):
        """Initialize the Gemini service.
        
        Args:
            api_key: Google AI API key
        """
        self.api_key = api_key
        self.client: Optional[genai.Client] = None
        self._initialize_client()
    
    def _initialize_client(self) -> None:
        """Initialize the Gemini client."""
        if self.api_key:
            try:
                self.client = genai.Client(api_key=self.api_key)
            except Exception as e:
                raise ConnectionError(f"Failed to initialize Gemini client: {e}")
    
    @property
    def is_configured(self) -> bool:
        """Check if the service is properly configured."""
        return bool(self.api_key and self.client)
    
    def generate_response(
        self,
        prompt: str,
        chat_history: list,
        model: str = "gemini-2.5-flash",
        temperature: float = 0.7,
        max_output_tokens: int = 2048,
        top_p: float = 0.95,
        top_k: int = 40,
        system_instruction: Optional[str] = None,
    ) -> str:
        """Generate a response from the AI model.
        
        Args:
            prompt: User's input message
            chat_history: List of previous messages
            model: Model name to use
            temperature: Sampling temperature
            max_output_tokens: Maximum response length
            top_p: Nucleus sampling parameter
            top_k: Top-k sampling parameter
            system_instruction: System instruction for the model
            
        Returns:
            Generated response text
            
        Raises:
            ValueError: If client is not configured
            Exception: If generation fails
        """
        if not self.is_configured:
            raise ValueError("Gemini client is not configured")
        
        # Build conversation contents
        contents = self._build_contents(chat_history, prompt)
        
        # Create generation config
        config = types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=max_output_tokens,
            top_p=top_p,
            top_k=top_k,
            system_instruction=system_instruction or None,
        )
        
        # Generate response
        response = self.client.models.generate_content(
            model=model,
            contents=contents,
            config=config,
        )
        
        return response.text
    
    def _build_contents(self, chat_history: list, new_prompt: str) -> list:
        """Build the contents list for the API call.
        
        Args:
            chat_history: Previous chat messages
            new_prompt: New user message
            
        Returns:
            List of content dictionaries
        """
        contents = []
        
        # Add chat history
        for msg in chat_history:
            role = "user" if msg["role"] == "user" else "model"
            contents.append({
                "role": role,
                "parts": [{"text": msg["content"]}]
            })
        
        # Add new user message
        contents.append({
            "role": "user",
            "parts": [{"text": new_prompt}]
        })
        
        return contents
