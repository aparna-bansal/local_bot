# ChatGPT Bot API

A modular ChatGPT-powered bot with FastAPI backend and configurable system prompts.

## Project Structure

```
local_bot/
├── src/chatbot/          # Main application package
│   ├── core/            # Core business logic
│   │   ├── config.py    # Configuration management
│   │   └── service.py   # ChatGPT service
│   ├── api/             # API layer
│   │   ├── models.py    # Request/response models
│   │   └── routes.py    # FastAPI routes
│   ├── client.py        # API client utilities
│   └── app.py          # FastAPI application
├── config/              # Configuration files
│   └── prompts.yaml     # System prompt definitions
├── tests/               # Test suite
│   └── test_suite.py    # Comprehensive test suite
├── .env                 # Environment variables
└── run.sh              # Application startup script
```

## Quick Start

1. Setup virtual environment:
```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

2. Configure API key:
```bash
cp .env.example .env
# Edit .env and set OPENAI_API_KEY
```

3. Run the application:
```bash
./run.sh
```

4. Test the application:
```bash
python tests/test_suite.py
```

## API Endpoints

### Chat
**POST** `/chat`

Send a message to ChatGPT with optional prompt customization.

#### Basic Request (Default Prompt)
```bash
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{"message": "What is Python?"}'
```

#### Using Predefined Prompt Types
```bash
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{
       "message": "What is Python?",
       "prompt_type": "technical"
     }'
```

#### Using Custom Prompts
```bash
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{
       "message": "What is Python?",
       "custom_prompt": "You are a senior software engineer who explains concepts using real-world analogies and practical examples."
     }'
```

### Available Prompts
**GET** `/prompts`

Lists all available prompt types and usage information.

### Health Check
**GET** `/health`

Server health status.

## Prompt Types

Available predefined prompt types:
- **default**: Standard helpful assistant
- **professional**: Formal, business-appropriate responses
- **creative**: Imaginative and creative responses
- **technical**: Programming and technical focused
- **casual**: Conversational and friendly tone
- **educational**: Teaching-oriented explanations

## Custom Prompt Examples

### Code Mentor
```json
{
  "message": "How do I use Python decorators?",
  "custom_prompt": "You are a patient coding mentor. Break down complex concepts into simple steps, provide multiple examples, and suggest best practices."
}
```

### Business Analyst
```json
{
  "message": "What are the benefits of automation?",
  "custom_prompt": "You are a business consultant focused on ROI and practical implementation. Always include metrics, costs, and real business benefits in your responses."
}
```

### Child-Friendly Educator
```json
{
  "message": "How do computers work?",
  "custom_prompt": "You are a patient teacher explaining things to a 10-year-old. Use simple words, fun analogies, and encourage curiosity. Never use technical jargon."
}
```

## Priority Rules

When both `prompt_type` and `custom_prompt` are provided, the `custom_prompt` takes precedence:

```json
{
  "message": "Explain machine learning",
  "prompt_type": "casual",
  "custom_prompt": "You are a university professor giving a formal lecture."
}
```

The formal professor prompt will be used, not the casual prompt.

## Configuration

### Environment Variables
Set in `.env` file:
- `OPENAI_API_KEY` (required)
- `OPENAI_MODEL` (default: gpt-3.5-turbo)
- `CHATGPT_PROMPT_TYPE` (default prompt type)
- `MAX_TOKENS` (default: 500)
- `TEMPERATURE` (default: 0.7)

### Custom Prompts
Edit `config/prompts.yaml` to customize predefined prompts:

```yaml
prompts:
  custom_type:
    role: "system"
    content: "Your custom system prompt here"
```

## Testing

Run the comprehensive test suite:
```bash
python tests/test_suite.py
```

This tests:
- Module imports and configuration
- API models and validation
- Service functionality with custom prompts
- API endpoints (if server is running)

## API Documentation

Interactive API documentation available at: `http://localhost:8000/docs`

## Development

Start development server:
```bash
./run.sh
```

The server runs on `http://localhost:8000` with automatic reload enabled.