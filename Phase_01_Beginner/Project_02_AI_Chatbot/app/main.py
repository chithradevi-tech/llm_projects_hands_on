from fastapi import FastAPI, HTTPException

from app.schemas import ChatRequest, ChatResponse
from app.llm_service import generate_response, MODEL_NAME


app = FastAPI(
    title="AI Chatbot",
    description="Conversation with Qwen3:4B using Ollama",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Welcome to AI Chatbot",
        "model": MODEL_NAME,
        "backend": "FastAPI",
        "status": "Running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model": MODEL_NAME,
        "ollama_url": "http://localhost:11434"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if request.messages[-1].role != "user":
        raise HTTPException(
            status_code=400,
            detail="The last conversation message must be from the user."
        )

    try:

        answer = generate_response(request.messages)

        return ChatResponse(
            answer=answer,
            model=MODEL_NAME,
            status="success"
        )

    except Exception as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )