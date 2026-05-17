# API Reference

Base URL: `http://localhost:5000`

## Health

`GET /api/health`

```json
{ "status": "healthy", "service": "whatsapp-automation-system" }
```

## Simulate message

`POST /api/simulate`

```json
{
  "sender": "whatsapp:+10000000000",
  "message": "pricing"
}
```

Response includes `reply`, `intent`, `match_type`, `conversation_id`.

## Logs

`GET /api/logs?limit=50`

`GET /api/logs/search?q=pricing`

## Stats

`GET /api/stats`

```json
{
  "total_messages": 10,
  "unique_senders": 3,
  "by_intent": { "greeting": 4, "pricing": 2 }
}
```

## FAQ

`GET /api/faq` — list entries  
`PUT /api/faq` — body: `{ "entries": [ ... ] }`

## Auto replies

`GET /api/auto-replies`  
`PUT /api/auto-replies` — full JSON document

## Webhooks (Twilio)

`POST /webhook/whatsapp` — inbound messages (form-encoded)  
`POST /webhook/status` — delivery status callbacks
