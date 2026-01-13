#!/bin/bash

echo "Starting ChatGPT Bot API..."

if [ ! -f ".env" ]; then
    echo "WARNING: .env file not found. Creating from template..."
    cp .env.example .env
    echo "Created .env file. Please add your OpenAI API key before running again."
    exit 1
fi

if grep -q "your_openai_api_key_here" .env; then
    echo "WARNING: Please set your OpenAI API key in the .env file"
    exit 1
fi

echo "Starting server..."
PYTHON_PATH=".venv/bin/python"

if [ ! -f "$PYTHON_PATH" ]; then
    echo "Virtual environment not found. Please run: python -m venv .venv && .venv/bin/pip install -r requirements.txt"
    exit 1
fi

PYTHONPATH="./src" $PYTHON_PATH -m chatbot.app