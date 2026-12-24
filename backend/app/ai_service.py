import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:generateContent"
)


def generate_grounded_answer(message, documents):

    if not API_KEY:
        raise RuntimeError("AI service is not configured.")

    references = []

    for doc in documents:
        references.append(
            f"Title: {doc['title']}\n"
            f"Content: {doc['content']}\n"
            f"Publisher: {doc['publisher']}\n"
            f"URL: {doc['url']}"
        )

    context = "\n\n".join(references)

    prompt = f"""
You are a healthcare information assistant.

Answer the user's question using ONLY the
reviewed medical reference material provided.

Rules:
1. Do not invent medical facts or references.
2. Do not diagnose the user.
3. Do not prescribe medication or dosages.
4. Explain uncertainty when evidence is insufficient.
5. Encourage consultation with qualified
   healthcare professionals when appropriate.
6. Never claim to replace a doctor.

REVIEWED MEDICAL REFERENCES:

{context}

USER QUESTION:

{message}
"""

    response = requests.post(
        API_URL,
        headers={
            "x-goog-api-key": API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ]
        },
        timeout=45
    )

    response.raise_for_status()

    data = response.json()

    return data["candidates"][0]["content"]["parts"][0]["text"]
