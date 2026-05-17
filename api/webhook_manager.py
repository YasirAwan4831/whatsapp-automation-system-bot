"""Webhook URL helpers for Twilio console configuration."""

from utils.config import Config


class WebhookManager:
    """Build public webhook URLs for Twilio sandbox setup."""

    @staticmethod
    def whatsapp_inbound_url() -> str:
        base = Config.PUBLIC_BASE_URL.rstrip("/")
        return f"{base}/webhook/whatsapp"

    @staticmethod
    def status_callback_url() -> str:
        base = Config.PUBLIC_BASE_URL.rstrip("/")
        return f"{base}/webhook/status"

    @staticmethod
    def setup_instructions() -> dict:
        return {
            "inbound_webhook": WebhookManager.whatsapp_inbound_url(),
            "status_callback": WebhookManager.status_callback_url(),
            "method": "POST",
            "note": "Use ngrok or similar to expose localhost when developing.",
        }
