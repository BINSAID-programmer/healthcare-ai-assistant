import json
import re

from .config import KNOWLEDGE_FILE


def load_documents():
    if not KNOWLEDGE_FILE.exists():
        return []

    try:
        data = json.loads(
            KNOWLEDGE_FILE.read_text(encoding="utf-8")
        )
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def retrieve_documents(query, limit=3):
    tokens = set(re.findall(r"[a-zA-Z]{3,}", query.lower()))

    results = []

    for doc in load_documents():
        searchable = (
            doc.get("title", "") + " " +
            doc.get("content", "")
        ).lower()

        score = sum(
            1 for token in tokens if token in searchable
        )

        if score:
            results.append((score, doc))

    results.sort(key=lambda item: item[0], reverse=True)

    return [
        doc for score, doc in results[:limit]
    ]
