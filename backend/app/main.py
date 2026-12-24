from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import (
    APP_NAME,
    APP_VERSION,
    API_PREFIX,
    CORS_ORIGINS
)
from .schemas import ChatRequest, ChatResponse
from .chat_service import answer_question

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Evidence-only healthcare information prototype."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


@app.get("/")
def root():
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "status": "running"
    }


@app.get(f"{API_PREFIX}/health")
def health():
    return {"status": "ok", "version": APP_VERSION}


@app.post(
    f"{API_PREFIX}/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):
    return answer_question(request.message)
