"""Twilio WhatsApp webhook routes."""

from flask import Blueprint, request, Response

from app.handlers import handle_webhook_message
from utils.security import validate_twilio_request
from app.logger_system import get_logger

logger = get_logger("app")
webhook_bp = Blueprint("webhook", __name__)


@webhook_bp.route("/webhook/whatsapp", methods=["POST"])
def whatsapp_webhook():
    """Receive inbound WhatsApp messages from Twilio."""
    if not validate_twilio_request(request):
        logger.warning("Invalid Twilio webhook signature")
        return Response("Forbidden", status=403)

    logger.info("Webhook received from %s", request.form.get("From", "unknown"))
    return handle_webhook_message()


@webhook_bp.route("/webhook/status", methods=["POST"])
def message_status():
    """Optional delivery status callback."""
    if not validate_twilio_request(request):
        return Response("Forbidden", status=403)

    sid = request.form.get("MessageSid", "")
    status = request.form.get("MessageStatus", "")
    logger.info("Message status | sid=%s status=%s", sid, status)
    return Response("", status=204)
