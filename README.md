# WhatsApp Automation System

A Python-based WhatsApp automation project designed to automate customer interactions using smart auto-replies and FAQ-based chatbot logic.

This system can receive messages, process user queries, generate automatic responses, and store conversation logs for monitoring and analytics.

The project is built using **Flask**, **Twilio WhatsApp API**, and Python automation workflows with a modular backend architecture.

## Features

- Auto Reply System with customizable templates
- FAQ Chatbot (services, pricing, contact, hours, portfolio, internship)
- Conversation Logging (SQLite + JSON)
- Webhook Integration with Twilio signature validation
- Admin Dashboard (dark theme, simulator, analytics)

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core backend |
| Flask | API & webhook server |
| Twilio | WhatsApp messaging |
| SQLite / JSON | Persistence |

## Quick Start

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python run.py
```

Open **http://localhost:5000/dashboard** to test the bot without Twilio.

## Twilio Setup

1. Copy `.env.example` to `.env` and add Twilio credentials.
2. Expose your server with ngrok: `ngrok http 5000`
3. Set `PUBLIC_BASE_URL` to your ngrok URL.
4. Configure Twilio Sandbox webhook: `POST {PUBLIC_BASE_URL}/webhook/whatsapp`

See [docs/setup_guide.md](docs/setup_guide.md) for full instructions.

## Project Structure

```
app/          Flask app, webhook, bot engine
core/         Intent detection, keyword matching
api/          Twilio integration
database/     SQLite, FAQ JSON, conversation logs
templates/    Dashboard pages
static/       CSS & JavaScript
tests/        pytest suite
docs/         Architecture & API docs
```

## Testing

```bash
pytest tests/ -v
python tests/verify_system.py
```

## Documentation

- [Setup Guide](docs/setup_guide.md)
- [Architecture](docs/architecture.md)
- [API Docs](docs/api_docs.md)

---

Developed as part of an **AI & Automation Internship** program.
