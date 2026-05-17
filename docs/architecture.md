# Architecture

## Overview

```
WhatsApp User
      │
      ▼
Twilio WhatsApp API
      │ POST /webhook/whatsapp
      ▼
Flask (app/webhook.py)
      │ validate signature (utils/security.py)
      ▼
BotEngine (app/bot_engine.py)
      │
      ├─► MessageProcessor → AutomationEngine
      │         ├─ AutoReplyManager (keyword)
      │         ├─ FAQManager (keyword + intent)
      │         └─ Intent detector + fallbacks
      │
      ├─► SQLite (database/db_manager.py)
      └─► JSON daily logs (database/conversation_logs/)
      │
      ▼
TwiML reply → Twilio → User
```

## Modules

| Layer | Responsibility |
|-------|----------------|
| `app/` | Flask routes, webhook, bot orchestration |
| `core/` | Intent detection, keyword matching, response logic |
| `api/` | Twilio client, webhook URL helpers |
| `database/` | SQLite + JSON persistence |
| `utils/` | Config, security, validators |
| `templates/` + `static/` | Admin dashboard |

## Response priority

1. Enabled auto-reply keyword match (score ≥ 0.3)
2. FAQ keyword match (score ≥ 0.25)
3. Intent-based FAQ answer
4. Unknown message template

## Security

- Twilio `X-Twilio-Signature` validation when `TWILIO_WEBHOOK_VALIDATE=1`
- HTML escaping on stored user text via `sanitize_text`
- Secrets only in `.env` (never committed)
