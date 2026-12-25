from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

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


INDEX_FILE = Path(__file__).parent / "static" / "index.html"


@app.get("/", include_in_schema=False)
def root():
    return FileResponse(INDEX_FILE)


@app.get(f"{API_PREFIX}/health")
def health():
    return {"status": "ok", "version": APP_VERSION}


@app.post(
    f"{API_PREFIX}/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):
    return answer_question(request.message)
