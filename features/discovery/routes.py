from datetime import datetime

from flask import Blueprint, render_template

from db import db
from features.identity.auth import current_user
from features.identity.models import User
from features.participation.models import participation
from . import services
from features.organization.models import StudySession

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

@bp.get("/sessions/<int:session_id>")
def session_detail(session_id):
    study_session = db.get_or_404(StudySession, session_id)
    user = current_user()

    organizer = db.session.get(User, study_session.organizer_id)

    participants = db.session.scalars(
        db.select(User)
        .join(participation, User.id == participation.c.user_id)
        .where(
            participation.c.study_session_id == session_id,
            User.id != study_session.organizer_id,
        )
        .order_by(User.display_name)
    ).all()

    taken = len(participants) + 1
    free = study_session.max_participants - taken
    joined = any(p.id == user.id for p in participants)
    is_organizer = study_session.organizer_id == user.id

    return render_template(
        "discovery/session_detail.html",
        study_session=study_session,
        organizer=organizer,
        participants=participants if joined or is_organizer else [],
        taken=taken,
        free=free,
        joined=joined,
        is_organizer=is_organizer,
        now=datetime.now()
    )