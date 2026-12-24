URGENT_TERMS = [
    "cannot breathe",
    "can't breathe",
    "difficulty breathing",
    "severe chest pain",
    "unconscious",
    "severe bleeding",
    "overdose",
    "suicide",
    "kill myself"
]

GENERAL_DISCLAIMER = (
    "This assistant provides general healthcare information. "
    "It does not diagnose diseases or replace a qualified healthcare professional."
)

URGENT_MESSAGE = (
    "This may be an emergency. Please seek immediate help from "
    "the nearest hospital or local emergency services. "
    "Do not rely on this AI assistant for emergency care."
)


def screen_message(message):
    text = message.lower()

    matched = [
        term for term in URGENT_TERMS
        if term in text
    ]

    return {
        "urgent": bool(matched),
        "flags": ["possible_urgent_language"] if matched else []
    }
