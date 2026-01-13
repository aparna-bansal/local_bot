"""Main FastAPI application"""

import logging
from fastapi import FastAPI
from .api.routes import router

# Configure logging
logging.basicConfig(level=logging.INFO)

# Create FastAPI app
app = FastAPI(
    title="ChatGPT Bot API",
    description="A simple bot powered by ChatGPT that accepts user queries and generates responses",
    version="1.0.0"
)

# Include API routes
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    from .core.config import settings
    uvicorn.run(app, host=settings.API_HOST, port=settings.API_PORT)