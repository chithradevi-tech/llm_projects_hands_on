from fastapi import FastAPI, HTTPException

from app.schemas import ChatRequest, ChatResponse

from app.llm_service import generate_response


app = FastAPI(
    title="First LLM Application",
    description="Local LLM application using Ollama, Qwen3:4B and FastAPI",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Welcome to First LLM Application",
        "model": "qwen3:4b",
        "backend": "FastAPI",
        "status": "Running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model": "qwen3:4b",
        "ollama_url": "http://localhost:11434"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        answer = generate_response(request.question)

        return ChatResponse(
            question=request.question,
            answer=answer,
            model="qwen3:4b",
            status="success"
        )

    except Exception as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )