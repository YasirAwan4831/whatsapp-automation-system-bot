# Setup Guide

## Prerequisites

- Python 3.10+
- [Twilio account](https://www.twilio.com/) with WhatsApp Sandbox enabled
- [ngrok](https://ngrok.com/) (or similar) for local webhook testing

## Installation

```bash
cd whatsapp-automation-bot
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` with your Twilio credentials:

```
TWILIO_ACCOUNT_SID=ACxxxxxxxx
TWILIO_AUTH_TOKEN=xxxxxxxx
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
PUBLIC_BASE_URL=https://your-ngrok-url.ngrok.io
TWILIO_WEBHOOK_VALIDATE=0        # set 1 in production
```

## Run locally

```bash
python run.py
```

- Dashboard: http://localhost:5000/dashboard
- Webhook: `{PUBLIC_BASE_URL}/webhook/whatsapp`

## Twilio Sandbox

1. Join the sandbox from Twilio Console (send the join code to the sandbox number).
2. In **Messaging → WhatsApp Sandbox Settings**, set:
   - **When a message comes in**: `POST` → `https://YOUR_URL/webhook/whatsapp`
3. Send a WhatsApp message to the sandbox number.

## Testing without Twilio

Use the dashboard **Live Simulator** or:

```bash
curl -X POST http://localhost:5000/api/simulate \
  -H "Content-Type: application/json" \
  -d "{\"sender\":\"whatsapp:+111\",\"message\":\"pricing\"}"
```

## Run tests

```bash
pytest tests/ -v
python tests/verify_system.py
```
