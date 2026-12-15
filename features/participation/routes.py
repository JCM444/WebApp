from datetime import datetime

from flask import Blueprint, render_template, redirect, url_for, flash, jsonify

from db import db
from features.identity.auth import current_user
from features.organization.models import StudySession
from .models import participation

bp = Blueprint('participation', __name__, template_folder="templates")

@bp.get("/meine-sessions")
def my_sessions():
    user = current_user()

    sessions = db.session.execute(
        db.select(StudySession)
        .join(participation, StudySession.id == participation.c.study_session_id)
        .where(participation.c.user_id == user.id)
        .order_by(StudySession.date.desc())
    ).scalars().all()

    return render_template(
        "participation/my_sessions.html",
        active_tab="participations",
        sessions=sessions,
        now=datetime.now()
    )

@bp.get("/api/me/sessions")
def api_my_sessions():
    user_id = current_user().id

    joined_ids = db.select(participation.c.study_session_id).where(
        participation.c.user_id == user_id
    )

    sessions = db.session.scalars(
        db.select(StudySession)
        .where(db.or_(
            StudySession.organizer_id == user_id,
            StudySession.id.in_(joined_ids)
        ))
        .order_by(StudySession.date, StudySession.id)
    ).all()

    result = []
    for s in sessions:
        result.append({
            "id": s.id,
            "title": s.title,
            "date": s.date.isoformat(timespec="seconds"),
            "location": s.location,
            "role": "organizer" if s.organizer_id == user_id else "participant",
            "cancelled": s.cancelled_at is not None
        })

    return jsonify(result), 200, {"Cache-Control": "no-store"}

@bp.post("/sessions/<int:session_id>/beitreten")
def join_session(session_id):
    user_id = current_user().id
    p = participation.c

    taken = (
        db.select(db.func.count() + 1)
        .select_from(participation)
        .where(
            p.study_session_id == StudySession.id,
            p.user_id != StudySession.organizer_id,
        )
        .scalar_subquery()
    )

    already_joined = db.select(p.user_id).where(
        p.study_session_id == session_id,
        p.user_id == user_id,
    ).exists()

    available = db.select(db.literal(user_id), StudySession.id).where(
        StudySession.id == session_id,
        StudySession.organizer_id != user_id,
        StudySession.cancelled_at.is_(None),
        StudySession.date > datetime.now(),
        taken < StudySession.max_participants,
        ~already_joined,
    )

    result = db.session.execute(
        participation.insert().from_select(
            ["user_id", "study_session_id"], available
        )
    )
    db.session.commit()

    if result.rowcount == 0:
        flash("Beitritt nicht möglich. Prüfe deine Teilnahme und die freien Plätze.")
        return redirect(url_for("discovery.index"))

    return redirect(url_for("discovery.index"))

@bp.post("/meine-sessions/<int:session_id>/verlassen")
def leave_session(session_id):
    active = db.select(StudySession.id).where(
        StudySession.id == session_id,
        StudySession.cancelled_at.is_(None),
        StudySession.date > datetime.now(),
    )

    db.session.execute(
        participation.delete().where(
            participation.c.user_id == current_user().id,
            participation.c.study_session_id.in_(active),
        )
    )
    db.session.commit()

    return redirect(url_for("participation.my_sessions"))
