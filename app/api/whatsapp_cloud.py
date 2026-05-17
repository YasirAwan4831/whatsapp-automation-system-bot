"""Meta WhatsApp Cloud API stub for future expansion."""

import requests

from utils.config import Config
from app.logger_system import get_logger

logger = get_logger("app")


class WhatsAppCloudAPI:
    """
    Placeholder for Meta WhatsApp Business Cloud API.
    Configure WHATSAPP_CLOUD_TOKEN and PHONE_NUMBER_ID in .env when migrating.
    """

    def __init__(self, token: str = "", phone_id: str = ""):
        self.token = token
        self.phone_id = phone_id
        self.base_url = "https://graph.facebook.com/v18.0"

    def send_text(self, to: str, text: str) -> dict:
        if not self.token or not self.phone_id:
            logger.warning("WhatsApp Cloud API not configured")
            return {"success": False, "error": "not_configured"}

        url = f"{self.base_url}/{self.phone_id}/messages"
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }
        payload = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "text",
            "text": {"body": text},
        }
        try:
            resp = requests.post(url, json=payload, headers=headers, timeout=30)
            resp.raise_for_status()
            return {"success": True, "data": resp.json()}
        except requests.RequestException as exc:
            logger.error("Cloud API error: %s", exc)
            return {"success": False, "error": str(exc)}
