"""Webhook security and Twilio request validation."""

from flask import Request

from utils.config import Config


def validate_twilio_request(request: Request) -> bool:
    """
    Validate incoming Twilio webhook signature.
    Skips validation when TWILIO_WEBHOOK_VALIDATE=0 (local dev).
    """
    if not Config.TWILIO_WEBHOOK_VALIDATE:
        return True

    if not Config.TWILIO_AUTH_TOKEN:
        return False

    try:
        from twilio.request_validator import RequestValidator

        validator = RequestValidator(Config.TWILIO_AUTH_TOKEN)
        signature = request.headers.get("X-Twilio-Signature", "")
        url = request.url
        params = request.form.to_dict() if request.form else {}
        return validator.validate(url, params, signature)
    except Exception:
        return False
