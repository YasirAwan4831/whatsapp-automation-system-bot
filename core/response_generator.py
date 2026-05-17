"""Build outbound WhatsApp message text from intents and FAQ matches."""

from core.intent_detector import Intent


DEFAULT_UNKNOWN = (
    "Thanks for your message! I didn't quite understand that.\n\n"
    "Try asking about:\n"
    "• Services\n• Pricing\n• Contact\n• Office hours\n• Portfolio\n• Internship\n\n"
    "Or type *help* for more options."
)

DEFAULT_HELP = (
    "🤖 *WhatsApp Automation Bot*\n\n"
    "I can help you with:\n"
    "1️⃣ Services — what we offer\n"
    "2️⃣ Pricing — plans & costs\n"
    "3️⃣ Contact — how to reach us\n"
    "4️⃣ Office timing\n"
    "5️⃣ Portfolio / projects\n"
    "6️⃣ Internship details\n\n"
    "Just type your question naturally!"
)

INTENT_FALLBACKS: dict[Intent, str] = {
    Intent.GREETING: (
        "Hello! 👋 Welcome to our WhatsApp assistant.\n"
        "How can I help you today? Type *help* to see options."
    ),
    Intent.HELP: DEFAULT_HELP,
    Intent.THANKS: "You're welcome! Happy to help. 😊",
    Intent.GOODBYE: "Goodbye! Have a great day. 👋",
}


def generate_from_faq_match(entry: dict) -> str:
    """Extract response text from a matched FAQ entry."""
    return entry.get("answer") or entry.get("response") or DEFAULT_UNKNOWN


def generate_from_intent(intent: Intent, faq_by_intent: dict | None = None) -> str | None:
    """Map intent to FAQ answer or built-in fallback."""
    if faq_by_intent and intent.value in faq_by_intent:
        return faq_by_intent[intent.value]
    return INTENT_FALLBACKS.get(intent)


def generate_unknown() -> str:
    return DEFAULT_UNKNOWN
