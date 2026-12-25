import json
import re

from .config import KNOWLEDGE_FILE

# Common words that say nothing about the medical topic.
STOPWORDS = set("""
about after all also and any are because been before but can could did does
explain for from get had has have help how into its just may medical more
not one other our out please should some such tell than that the their them
then there these they this topic unknown very was what when where which who
why will with would you your
ambayo gani hii hivi hiyo huo kama kwa kwenye lakini nini sana wake yake yangu
""".split())


def tokenize(text):
    return set(re.findall(r"[a-z]{3,}", text.lower())) - STOPWORDS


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
    tokens = tokenize(query)

    results = []

    for doc in load_documents():
        searchable = (
            doc.get("title", "") + " " +
            doc.get("content", "")
        )

        score = len(tokens & tokenize(searchable))

        if score:
            results.append((score, doc))

    results.sort(key=lambda item: item[0], reverse=True)

    return [
        doc for score, doc in results[:limit]
    ]
