"""API routes for the chatbot service"""

import logging
from fastapi import APIRouter, HTTPException
from .models import ChatRequest, ChatResponse, HealthResponse, PromptsResponse
from ..core.service import chatgpt_service
from ..core.config import prompt_config

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/", tags=["info"])
async def root():
    """Root endpoint with basic information about the API."""
    return {
        "message": "ChatGPT Bot API is running!",
        "version": "1.0.0",
        "endpoints": {
            "chat": "/chat - POST endpoint to send messages to ChatGPT",
            "prompts": "/prompts - GET endpoint to list available prompt types",
            "health": "/health - GET endpoint to check API health"
        }
    }

@router.get("/health", response_model=HealthResponse, tags=["health"])
async def health_check():
    """Health check endpoint."""
    return HealthResponse(status="healthy", service="ChatGPT Bot API")

@router.get("/prompts", response_model=PromptsResponse, tags=["prompts"])
async def list_prompts():
    """List available prompt types and their descriptions."""
    try:
        available_prompts = prompt_config.list_available_prompts()
        prompts_info = {}
        
        for prompt_type in available_prompts:
            prompts_info[prompt_type] = {
                "description": prompt_config.get_prompt_description(prompt_type)
            }
        
        return PromptsResponse(
            available_prompts=prompts_info,
            usage="Include 'prompt_type' in your chat request to use a specific prompt, or 'custom_prompt' to provide your own system prompt",
            example={
                "message": "Hello!",
                "prompt_type": "professional"
            }
        )
    except Exception as e:
        logger.error(f"Error listing prompts: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to list prompts: {str(e)}"
        )

@router.post("/chat", response_model=ChatResponse, tags=["chat"])
async def chat_with_bot(request: ChatRequest):
    """
    Send a message to ChatGPT and get a response.
    
    - **message**: The user's message/question for ChatGPT
    - **prompt_type**: (Optional) Type of system prompt to use
    - **custom_prompt**: (Optional) Custom system prompt to override predefined prompts
    
    Returns the ChatGPT response along with status information.
    """
    try:
        if not request.message or not request.message.strip():
            raise HTTPException(
                status_code=400, 
                detail="Message cannot be empty"
            )
        
        logger.info(f"Received chat request: {request.message[:50]}...")
        if request.custom_prompt:
            logger.info(f"Using custom prompt: {request.custom_prompt[:50]}...")
        elif request.prompt_type:
            logger.info(f"Using prompt type: {request.prompt_type}")
        
        bot_response = await chatgpt_service.generate_response(
            request.message, 
            request.prompt_type, 
            request.custom_prompt
        )
        
        logger.info(f"Generated response: {bot_response[:50]}...")
        
        return ChatResponse(
            response=bot_response,
            status="success"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing chat request: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate response: {str(e)}"
        )