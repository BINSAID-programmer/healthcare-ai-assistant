from .retrieval import retrieve_documents
from .safety import (
    screen_message,
    GENERAL_DISCLAIMER,
    URGENT_MESSAGE
)


def answer_question(message):
    safety = screen_message(message)

    if safety["urgent"]:
        return {
            "answer": URGENT_MESSAGE,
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
        passages = []

        for doc in documents:
            passages.append(
                f"{doc['title']}\n"
                f"{doc['content']}\n"
                f"Source: {doc['publisher']} - {doc['url']}"
            )

        answer = (
            "Relevant reference material:\n\n"
            + "\n\n".join(passages)
            + "\n\nThese references are not a diagnosis."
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
