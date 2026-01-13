"""API models and schemas"""

from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    message: str
    prompt_type: Optional[str] = None
    custom_prompt: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Hello, how are you today?",
                "prompt_type": "default",
                "custom_prompt": "You are a helpful assistant specialized in Python programming."
            }
        }

class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    response: str
    status: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "response": "Hello! I'm doing well, thank you for asking. How can I help you today?",
                "status": "success"
            }
        }

class HealthResponse(BaseModel):
    """Response model for health endpoint."""
    status: str
    service: str

class PromptsResponse(BaseModel):
    """Response model for prompts endpoint."""
    available_prompts: dict
    usage: str
    example: dict