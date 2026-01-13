"""ChatGPT service implementation"""

from typing import Optional
from openai import OpenAI
from .config import settings, prompt_config

class ChatGPTService:
    """ChatGPT service for generating responses."""
    
    def __init__(self):
        """Initialize the ChatGPT service with OpenAI client."""
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        self.max_tokens = settings.MAX_TOKENS
        self.temperature = settings.TEMPERATURE
    
    async def generate_response(self, user_message: str, prompt_type: Optional[str] = None, custom_prompt: Optional[str] = None) -> str:
        """
        Generate a response from ChatGPT based on the user's message.
        
        Args:
            user_message: The user's input message
            prompt_type: Type of system prompt to use (ignored if custom_prompt is provided)
            custom_prompt: Custom system prompt to use instead of predefined prompts
            
        Returns:
            ChatGPT's response
            
        Raises:
            Exception: If there's an error with the OpenAI API call
        """
        try:
            # Use custom prompt if provided, otherwise use prompt from config
            if custom_prompt:
                system_prompt = {"role": "system", "content": custom_prompt}
            else:
                system_prompt = prompt_config.get_system_prompt(prompt_type)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    system_prompt,
                    {"role": "user", "content": user_message}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            raise Exception(f"Error generating response: {str(e)}")

# Global service instance
chatgpt_service = ChatGPTService()