from flask import Blueprint, render_template

from db import db
from features.identity.auth import current_user
from features.participation.models import participation
from . import services

bp = Blueprint("discovery", __name__, template_folder="templates")

@bp.get("/sessions")
def index():
    sessions = services.get_all_sessions()

    joined_ids = set(db.session.scalars(
        db.select(participation.c.study_session_id)
        .where(participation.c.user_id == current_user().id)
    ))

    return render_template(
        "discovery/discovery.html",
        sessions=sessions,
        joined_ids=joined_ids,
        count_participants=services.count_participants,
    )