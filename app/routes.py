"""Dashboard and REST API routes."""

from flask import Blueprint, render_template

from app.handlers import (
    handle_get_auto_replies,
    handle_get_faq,
    handle_get_logs,
    handle_get_stats,
    handle_search_logs,
    handle_simulate_message,
    handle_update_auto_replies,
    handle_update_faq,
)

main_bp = Blueprint("main", __name__)
api_bp = Blueprint("api", __name__, url_prefix="/api")


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@main_bp.route("/logs")
def logs_page():
    return render_template("logs.html")


@main_bp.route("/analytics")
def analytics():
    return render_template("analytics.html")


@main_bp.route("/settings")
def settings():
    return render_template("settings.html")


@api_bp.route("/health")
def health():
    return {"status": "healthy", "service": "whatsapp-automation-system"}


@api_bp.route("/logs", methods=["GET"])
def api_logs():
    return handle_get_logs()


@api_bp.route("/logs/search", methods=["GET"])
def api_search_logs():
    return handle_search_logs()


@api_bp.route("/stats", methods=["GET"])
def api_stats():
    return handle_get_stats()


@api_bp.route("/simulate", methods=["POST"])
def api_simulate():
    return handle_simulate_message()


@api_bp.route("/faq", methods=["GET"])
def api_faq_get():
    return handle_get_faq()


@api_bp.route("/faq", methods=["PUT"])
def api_faq_put():
    return handle_update_faq()


@api_bp.route("/auto-replies", methods=["GET"])
def api_auto_get():
    return handle_get_auto_replies()


@api_bp.route("/auto-replies", methods=["PUT"])
def api_auto_put():
    return handle_update_auto_replies()
