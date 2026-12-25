import re

GENERAL_DISCLAIMER = (
    "This assistant provides general healthcare information. "
    "It does not diagnose diseases or replace a qualified healthcare professional."
)

URGENT_MESSAGE = (
    "This may be an emergency. Please seek immediate help from "
    "the nearest hospital or call emergency services (112 in Tanzania). "
    "Do not rely on this AI assistant for emergency care."
)

URGENT_MESSAGE_SW = (
    "Hii inaweza kuwa dharura. Tafadhali tafuta msaada sasa hivi "
    "kwenye hospitali iliyo karibu au piga 112 (Tanzania). "
    "Usitegemee msaidizi huyu wa AI kwa huduma ya dharura."
)

SELF_HARM_MESSAGE = (
    "I'm very sorry you are going through this. You deserve help right now. "
    "Please call 112 (Tanzania) or your local emergency number, or go to the "
    "nearest hospital. Tell someone you trust and ask them to stay with you."
)

SELF_HARM_MESSAGE_SW = (
    "Pole sana kwa unayopitia. Unastahili kupata msaada sasa hivi. "
    "Tafadhali piga 112 (Tanzania) au nenda hospitali iliyo karibu. "
    "Mwambie mtu unayemwamini na umwombe akae nawe."
)

# (pattern, language). Matched against normalised, lower-case text.
SELF_HARM_PATTERNS = [
    (r"suicid", "en"),
    (r"kill(ing)? myself", "en"),
    (r"(end|take|taking|ending) my (own )?life", "en"),
    (r"want(ed)? to die", "en"),
    (r"(hurt|harm|cut)(ting)? myself", "en"),
    (r"kujiua", "sw"),
    (r"(nataka|natamani) kufa", "sw"),
    (r"kujidhuru|kujiumiza", "sw"),
]

EMERGENCY_PATTERNS = [
    (r"(cannot|can't|cant|unable to) breathe", "en"),
    (r"(not|stopped) breathing", "en"),
    (r"(difficulty|trouble) breathing", "en"),
    (r"severe chest pain|chest pain (that )?is (very )?severe", "en"),
    (r"unconscious|passed out|not waking up", "en"),
    (r"severe bleeding|bleeding (heavily|a lot)|won't stop bleeding", "en"),
    (r"overdose|poisoned|swallowed poison", "en"),
    (r"seizure|convulsion|choking|heart attack|stroke", "en"),
    (r"(siwezi|hawezi|anashindwa|nashindwa) (ku)?pumua", "sw"),
    (r"(hapumui|sipumui)", "sw"),
    (r"(shida|tatizo) (ya|la) kupumua", "sw"),
    (r"maumivu makali (ya|ya kwenye) kifua", "sw"),
    (r"(amezimia|amepoteza fahamu|haamki)", "sw"),
    (r"(damu nyingi|damu haikatiki|anavuja damu sana)", "sw"),
    (r"(amekunywa|nimekunywa|amemeza|nimemeza) sumu", "sw"),
    (r"degedege|kifafa|amekabwa|kiharusi|mshtuko wa moyo", "sw"),
]


def normalise(message):
    text = message.lower()
    text = re.sub("[\u2018\u2019\u02bc\u00b4`]", "'", text)
    return re.sub(r"\s+", " ", text)


def _first_language(text, patterns):
    for pattern, language in patterns:
        if re.search(rf"\b(?:{pattern})", text):
            return language
    return None


def screen_message(message):
    text = normalise(message)

    language = _first_language(text, SELF_HARM_PATTERNS)
    if language:
        return {
            "urgent": True,
            "flags": ["possible_urgent_language", "possible_self_harm"],
            "message": (
                SELF_HARM_MESSAGE_SW if language == "sw"
                else SELF_HARM_MESSAGE
            )
        }

    language = _first_language(text, EMERGENCY_PATTERNS)
    if language:
        return {
            "urgent": True,
            "flags": ["possible_urgent_language"],
            "message": (
                URGENT_MESSAGE_SW if language == "sw"
                else URGENT_MESSAGE
            )
        }

    return {"urgent": False, "flags": [], "message": None}
