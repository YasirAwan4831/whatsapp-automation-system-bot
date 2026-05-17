"""Request handlers for webhook and dashboard API."""

from flask import jsonify, request

from app.bot_engine import BotEngine
from app.faq_manager import FAQManager
from app.auto_reply import AutoReplyManager
from database.db_manager import DatabaseManager
from api.twilio_api import TwilioWhatsAppClient
from utils.validators import sanitize_text
from app.logger_system import get_logger

logger = get_logger("app")
bot = BotEngine()
db = DatabaseManager()
faq_manager = FAQManager()
auto_reply_manager = AutoReplyManager()
twilio_client = TwilioWhatsAppClient()


def handle_webhook_message():
    """Process Twilio webhook form data and reply via TwiML."""
    from twilio.twiml.messaging_response import MessagingResponse

    sender = request.form.get("From", "")
    body = request.form.get("Body", "")

    if not sender:
        return jsonify({"error": "Missing sender"}), 400

    result = bot.handle_incoming(sender, body)
    reply_text = result["reply"]

    # TwiML is the primary reply channel for Twilio webhooks
    twiml = MessagingResponse()
    twiml.message(reply_text)

    # Also attempt REST send when credentials exist (status tracking)
    if twilio_client.is_configured():
        twilio_client.send_message(sender, reply_text)

    return str(twiml), 200, {"Content-Type": "application/xml"}


def handle_simulate_message() -> tuple:
    """Dashboard/API test endpoint without Twilio."""
    data = request.get_json(silent=True) or {}
    sender = data.get("sender", "whatsapp:+10000000000")
    body = data.get("message", "")
    result = bot.handle_incoming(sender, body)
    return jsonify({"status": "ok", **result})


def handle_get_logs() -> tuple:
    limit = request.args.get("limit", 50, type=int)
    return jsonify({"logs": db.get_recent(limit=min(limit, 200))})


def handle_get_stats() -> tuple:
    return jsonify(db.get_stats())


def handle_search_logs() -> tuple:
    q = request.args.get("q", "")
    if not q:
        return jsonify({"logs": []})
    return jsonify({"logs": db.search(sanitize_text(q, 200))})


def handle_get_faq() -> tuple:
    return jsonify({"entries": faq_manager.get_all_entries()})


def handle_update_faq() -> tuple:
    data = request.get_json(silent=True) or {}
    entries = data.get("entries")
    if entries is None:
        return jsonify({"error": "entries required"}), 400
    ok = faq_manager.save_entries(entries)
    return jsonify({"success": ok})


def handle_get_auto_replies() -> tuple:
    return jsonify({"data": auto_reply_manager._load()})


def handle_update_auto_replies() -> tuple:
    data = request.get_json(silent=True) or {}
    ok = auto_reply_manager.save_data(data)
    return jsonify({"success": ok})
