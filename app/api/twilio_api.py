"""Twilio WhatsApp messaging client."""

from utils.config import Config
from app.logger_system import get_logger

logger = get_logger("app")


class TwilioWhatsAppClient:
    """Send outbound WhatsApp messages via Twilio REST API."""

    def __init__(self):
        self.account_sid = Config.TWILIO_ACCOUNT_SID
        self.auth_token = Config.TWILIO_AUTH_TOKEN
        self.from_number = Config.TWILIO_WHATSAPP_FROM

    def is_configured(self) -> bool:
        return bool(self.account_sid and self.auth_token)

    def send_message(self, to: str, body: str) -> dict:
        """
        Send WhatsApp message. Returns success dict; in dev without credentials,
        logs and returns simulated success so local testing works.
        """
        if not self.is_configured():
            logger.info("[DEV] Simulated send to %s: %s", to, body[:80])
            return {"success": True, "simulated": True, "sid": "DEV_SIMULATED"}

        try:
            from twilio.rest import Client

            client = Client(self.account_sid, self.auth_token)
            message = client.messages.create(
                body=body,
                from_=self.from_number,
                to=to,
            )
            return {"success": True, "sid": message.sid, "simulated": False}
        except Exception as exc:
            logger.error("Twilio send error: %s", exc)
            return {"success": False, "error": str(exc)}
