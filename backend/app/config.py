from pathlib import Path
import os

APP_NAME = "Healthcare AI Assistant"
APP_VERSION = "0.1.0"
API_PREFIX = "/api/v1"

CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:3000,http://127.0.0.1:3000"
).split(",")

KNOWLEDGE_FILE = (
    Path(__file__).resolve().parents[2]
    / "knowledge"
    / "documents.json"
)
