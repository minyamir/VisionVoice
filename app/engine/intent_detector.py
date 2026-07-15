import re

from app.engine.command_registry import find_command


FILLER_WORDS = [
    "please",
    "can",
    "could",
    "you",
    "would",
    "kindly",
    "for",
    "me",
    "hey",
    "vision",
    "assistant",
    "i",
    "want",
    "to",
]


def normalize(text: str) -> str:
    """
    Clean sentence before checking commands.
    """

    text = text.lower()

    text = re.sub(r"[^\w\s]", "", text)

    words = text.split()

    words = [w for w in words if w not in FILLER_WORDS]

    return " ".join(words)


def detect_intent(text: str):

    cleaned = normalize(text)

    result = find_command(cleaned)

    if result:
        return {
            "success": True,
            "original": text,
            "normalized": cleaned,
            "intent": result,
        }

    return {
        "success": False,
        "original": text,
        "normalized": cleaned,
        "intent": None,
    }