from fastapi import FastAPI, HTTPException

from app.schemas import (
    SummarizeRequest,
    SummarizeResponse
)

from app.llm_service import (
    generate_summary,
    estimate_tokens,
    MODEL_NAME
)


app = FastAPI(
    title="AI Text Summarizer",
    description="Text summarization using Ollama and Qwen3:4B",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Welcome to AI Text Summarizer",
        "model": MODEL_NAME,
        "status": "Running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model": MODEL_NAME
    }


@app.post(
    "/summarize",
    response_model=SummarizeResponse
)
def summarize(request: SummarizeRequest):

    try:

        summary = generate_summary(
            request.text,
            request.summary_length
        )

        token_count = estimate_tokens(request.text)

        return SummarizeResponse(

            original_text=request.text,

            summary=summary,

            original_characters=len(request.text),

            estimated_tokens=token_count,

            model=MODEL_NAME,

            status="success"
        )

    except Exception as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )