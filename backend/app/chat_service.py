import logging

from .retrieval import retrieve_documents
from .safety import (
    screen_message,
    GENERAL_DISCLAIMER
)
from .ai_service import generate_grounded_answer

logger = logging.getLogger(__name__)


def answer_question(message):
    safety = screen_message(message)

    if safety["urgent"]:
        return {
            "answer": safety["message"],
            "evidence_found": False,
            "sources": [],
            "safety_flags": safety["flags"],
            "disclaimer": GENERAL_DISCLAIMER
        }

    documents = retrieve_documents(message)

    if not documents:
        answer = (
            "I cannot provide an evidence-backed answer yet. "
            "No relevant reviewed medical source was found. "
            "Please consult a qualified healthcare professional "
            "for personal medical concerns."
        )
    else:
        try:
            answer = generate_grounded_answer(
                message,
                documents
            )
        except Exception as error:
            # Log the type only: messages may hold personal health details.
            logger.error("AI service failed: %s", type(error).__name__)
            documents = []
            answer = (
                "Our AI service is temporarily unavailable. "
                "Please try again later or consult a "
                "qualified healthcare professional."
            )

    sources = [
        {
            "document_id": doc["document_id"],
            "title": doc["title"],
            "publisher": doc["publisher"],
            "url": doc["url"],
            "reviewed_on": doc["reviewed_on"]
        }
        for doc in documents
    ]

    return {
        "answer": answer,
        "evidence_found": bool(documents),
        "sources": sources,
        "safety_flags": safety["flags"],
        "disclaimer": GENERAL_DISCLAIMER
    }
