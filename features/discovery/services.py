from datetime import datetime
from db import db
from features.organization.models import StudySession
from features.participation.models import participation


def get_all_sessions():
    """Alle kommenden, nicht abgesagten Sessions, nach Datum sortiert."""
    return db.session.execute(
        db.select(StudySession)
        .filter_by(cancelled_at=None)
        .where(StudySession.date >= datetime.now())
        .order_by(StudySession.date)
    ).scalars().all()


def count_participants(session_id):
    """Zählt den Organisator und alle weiteren Teilnehmer einer Session."""
    p = participation.c

    return db.session.execute(
        db.select(db.func.count() + 1)
        .select_from(participation)
        .join(StudySession, StudySession.id == p.study_session_id)
        .where(
            p.study_session_id == session_id,
            p.user_id != StudySession.organizer_id,
        )
    ).scalar()

