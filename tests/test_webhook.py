"""Tests for Flask webhook and API routes."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import create_app
from utils.config import Config


@pytest.fixture
def client():
    Config.ensure_dirs()
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_health_endpoint(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "healthy"


def test_simulate_endpoint(client):
    res = client.post(
        "/api/simulate",
        json={"sender": "whatsapp:+111", "message": "hello"},
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "ok"
    assert "reply" in data


def test_webhook_rejects_without_signature_when_validating(client, monkeypatch):
    monkeypatch.setattr(Config, "TWILIO_WEBHOOK_VALIDATE", True)
    monkeypatch.setattr(Config, "TWILIO_AUTH_TOKEN", "test_token")
    res = client.post(
        "/webhook/whatsapp",
        data={"From": "whatsapp:+111", "Body": "hi"},
    )
    assert res.status_code == 403


def test_webhook_accepts_when_validation_disabled(client, monkeypatch):
    monkeypatch.setattr(Config, "TWILIO_WEBHOOK_VALIDATE", False)
    res = client.post(
        "/webhook/whatsapp",
        data={"From": "whatsapp:+111", "Body": "pricing"},
    )
    assert res.status_code == 200
    assert b"<Response>" in res.data or b"<response>" in res.data.lower()
    assert b"pricing" in res.data.lower() or b"starter" in res.data.lower()
