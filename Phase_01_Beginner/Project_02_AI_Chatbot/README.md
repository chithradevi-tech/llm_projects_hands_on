
# Project 02 - AI Chatbot

## Project Overview

An AI chatbot that supports conversations with an LLM using Ollama and Qwen3:4B.

## Technologies

- Python
- FastAPI
- Streamlit
- Ollama
- Qwen3:4B
- Pydantic
- Requests

## Features

- Chat with a local LLM
- Conversation history
- Context-aware responses
- Clear chat option
- FastAPI REST API
- Streamlit chatbot interface
- Input validation

## Model Setup

Install Ollama:

https://ollama.com/download

Pull the model:

```bash
ollama pull qwen3:4b
```

Check installed models:

```bash
ollama list
```

Test the model:

```bash
ollama run qwen3:4b
```

## Project Setup

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Backend

```bash
python -m uvicorn app.main:app --reload
```

Backend:

http://127.0.0.1:8000

Swagger:

http://127.0.0.1:8000/docs

## Run Frontend

Open another terminal and activate the same virtual environment.

```bash
venv\Scripts\activate
```

Run Streamlit:

```bash
python -m streamlit run frontend/streamlit_app.py
```

Frontend:

http://localhost:8501

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home |
| GET | /health | Health check |
| POST | /chat | Chat with LLM |

## API Testing

### POST

http://127.0.0.1:8000/chat

### Request Body

```json
{
    "messages": [
        {
            "role": "user",
            "content": "My name is Ravi."
        },
        {
            "role": "assistant",
            "content": "Nice to meet you, Ravi!"
        },
        {
            "role": "user",
            "content": "What is my name?"
        }
    ]
}
```

### Expected Response

```json
{
    "answer": "Your name is Ravi.",
    "model": "qwen3:4b",
    "status": "success"
}
```

## Testing Questions

1. My name is Ravi.
2. What is my name?
3. I am learning Python.
4. Which programming language am I learning?
5. Explain Python in simple words.
6. What did I ask you earlier?
7. What is the difference between Python and JavaScript?

## Learning Concepts

- What is an LLM?
- What is Ollama?
- What is Qwen3:4B?
- What is the Ollama Chat API?
- What is conversation history?
- What is conversation memory?
- What are user and assistant roles?
- What is context in an LLM?
- What is Streamlit session state?
- How does FastAPI communicate with Ollama?

## Limitations

- No database.
- Conversation history is maintained in Streamlit session state.
- Conversation history is sent to Ollama with each request.
- No permanent chat storage.
- No token streaming.
