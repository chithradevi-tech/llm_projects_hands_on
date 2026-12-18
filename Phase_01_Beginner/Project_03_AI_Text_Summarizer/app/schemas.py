from typing import Literal

from pydantic import BaseModel, Field


class SummarizeRequest(BaseModel):

    text: str = Field(
        min_length=20,
        max_length=12000,
        description="Text to summarize"
    )

    summary_length: Literal[
        "short",
        "medium",
        "detailed"
    ] = "medium"


class SummarizeResponse(BaseModel):

    original_text: str

    summary: str

    original_characters: int

    estimated_tokens: int

    model: str

    status: str