from flask import Blueprint, render_template
from .import services

bp = Blueprint("discovery", __name__, template_folder="templates")

@bp.get("/sessions")
def index():
    sessions = services.get_all_sessions()
    return render_template(
        "discovery/discovery.html",
        sessions=sessions,
        count_participants=services.count_participants,
    )
