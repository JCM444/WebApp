from datetime import datetime

from flask import Blueprint, render_template, request

from db import db
from features.identity.auth import current_user
from features.identity.models import User
from features.participation.models import participation
from . import services
from features.organization.models import StudySession

bp = Blueprint("discovery", __name__, template_folder="templates")

@bp.get("/sessions")
def index():
    q = request.args.get("q", "").strip()
    module_id = request.args.get("module", type=int)
    period = request.args.get("period", type=int)

    sessions = services.get_all_sessions(q, module_id, period)
    sessions_any_module = services.get_all_sessions(q, None, period)

    joined_ids = set(db.session.scalars(
        db.select(participation.c.study_session_id)
        .where(participation.c.user_id == current_user().id)
    ))

    return render_template(
        "discovery/discovery.html",
        sessions=sessions,
        joined_ids=joined_ids,
        count_participants=services.count_participants,
        q=q,
        module_id=module_id,
        period=period,
        modules=services.count_by_module(sessions_any_module),
        count_all_modules=len(sessions_any_module),
        count_all_dates=len(services.get_all_sessions(q, module_id, None)),
        count_next_7=len(services.get_all_sessions(q, module_id, 7)),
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