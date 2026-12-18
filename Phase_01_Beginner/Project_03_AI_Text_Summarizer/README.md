
# Project 03 - AI Text Summarizer

## Project Overview

An AI-powered text summarization application built using Ollama, Qwen3:4B, FastAPI, and Streamlit.

The application accepts long text and generates a shorter summary using a local LLM.

## Technologies

- Python
- Ollama
- Qwen3:4B
- FastAPI
- Streamlit
- Pydantic
- Requests

## Features

- Summarize long text
- Short summary
- Medium summary
- Detailed summary
- Character counting
- Approximate token counting
- Input validation
- Download generated summary
- Local LLM inference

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

ollama run qwen3:4b

## Project Setup

Create virtual environment:

```bash
python -m venv venv
```

Activate:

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

Open another terminal.

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Run:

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
| POST | /summarize | Generate summary |

## API Testing

POST:

http://127.0.0.1:8000/summarize

Request:

```json
{
    "text": "Artificial Intelligence is a branch of computer science that focuses on creating machines capable of performing tasks that typically require human intelligence.",
    "summary_length": "short"
}
```

## LLM Concepts

- What is text summarization?
- What is context in an LLM?
- What is a context window?
- What are tokens?
- What are token limits?
- What happens when input exceeds the context window?
- What is prompt engineering?
- What is temperature?
- What is inference?

## Limitations

- Uses approximate token counting.
- No document upload in this version.
- No chunking for large documents.
- No database.
- No streaming output.
- Summary accuracy depends on the model and input.

Testing Data:

Artificial Intelligence (AI) is a branch of computer science that focuses on creating machines capable of performing tasks that normally require human intelligence. These tasks include learning, problem-solving, decision-making, understanding natural language, and recognizing images. AI is widely used in healthcare, education, banking, transportation, and manufacturing. Machine Learning and Deep Learning are important technologies used in AI development. Machine Learning allows computers to learn from data and improve their performance without being explicitly programmed for every task. Deep Learning uses neural networks to process complex information such as images, audio, and text. Today, AI applications include chatbots, virtual assistants, recommendation systems, fraud detection, and self-driving technologies.