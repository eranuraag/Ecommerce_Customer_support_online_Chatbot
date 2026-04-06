import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from fastapi import FastAPI
from pydantic import BaseModel
from src.service import run_chat


app = FastAPI(title="Customer Support AI API")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    answer: str
    confidence: float
    fallback: bool
    sources: list


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    result = run_chat(request.message)

    return ChatResponse(
        answer=result["answer"],
        confidence=result["confidence"],
        fallback=result["fallback"],
        sources=result["sources"],
    )