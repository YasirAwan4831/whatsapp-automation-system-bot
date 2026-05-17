"""Development server launcher."""

from app import create_app
from utils.config import Config
from api.webhook_manager import WebhookManager

if __name__ == "__main__":
    app = create_app()
    urls = WebhookManager.setup_instructions()
    print("\n" + "=" * 60)
    print("  WhatsApp Automation System")
    print("=" * 60)
    print(f"  Dashboard:  http://localhost:{Config.PORT}/dashboard")
    print(f"  Webhook:    {urls['inbound_webhook']}")
    print(f"  Health:     http://localhost:{Config.PORT}/api/health")
    print("=" * 60 + "\n")
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
