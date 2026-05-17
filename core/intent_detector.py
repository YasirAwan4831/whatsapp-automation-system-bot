"""Rule-based intent detection for WhatsApp messages."""

import re
from enum import Enum


class Intent(str, Enum):
    GREETING = "greeting"
    SERVICES = "services"
    PRICING = "pricing"
    CONTACT = "contact"
    TIMING = "timing"
    PORTFOLIO = "portfolio"
    INTERNSHIP = "internship"
    HELP = "help"
    THANKS = "thanks"
    GOODBYE = "goodbye"
    UNKNOWN = "unknown"


INTENT_PATTERNS: dict[Intent, list[str]] = {
    Intent.GREETING: [
        r"\b(hi|hello|hey|good\s*(morning|afternoon|evening)|salam|assalam)\b",
    ],
    Intent.SERVICES: [
        r"\b(service|services|what do you do|offerings|solutions)\b",
    ],
    Intent.PRICING: [
        r"\b(price|pricing|cost|fee|charges|how much|rate)\b",
    ],
    Intent.CONTACT: [
        r"\b(contact|email|phone|reach|call|address|location)\b",
    ],
    Intent.TIMING: [
        r"\b(timing|hours|open|office hours|working hours|schedule)\b",
    ],
    Intent.PORTFOLIO: [
        r"\b(portfolio|projects|work samples|case stud)\b",
    ],
    Intent.INTERNSHIP: [
        r"\b(internship|intern|trainee|apply|application)\b",
    ],
    Intent.HELP: [
        r"\b(help|support|assist|menu|options)\b",
    ],
    Intent.THANKS: [
        r"\b(thank|thanks|thx|appreciate)\b",
    ],
    Intent.GOODBYE: [
        r"\b(bye|goodbye|see you|later|good night)\b",
    ],
}


def detect_intent(message: str) -> Intent:
    """Detect primary user intent from message text."""
    text = (message or "").lower().strip()
    if not text:
        return Intent.UNKNOWN

    for intent, patterns in INTENT_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return intent

    return Intent.UNKNOWN
