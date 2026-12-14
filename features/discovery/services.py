from datetime import datetime, timedelta
from collections import Counter
from db import db
from features.organization.models import Module, StudySession
from features.participation.models import participation


def get_all_sessions(q="", module_id=None, period=None):
    """Anstehende, nicht abgesagte Sessions, optional gefilter, nach Datum sortiert """
    query = (
        db.select(StudySession)
        .filter_by(cancelled_at=None)
        .where(StudySession.date >= datetime.now())
        .join(StudySession.module)
    )

    if q:
        pattern = f"%{q}%"
        query = query.where(db.or_(
            StudySession.title.ilike(pattern),
            Module.name.ilike(pattern),
        ))

    if module_id:
        query = query.where(StudySession.module_id == module_id)

    if period:
        query = query.where(StudySession.date <= datetime.now() + timedelta(days=period))

    return db.session.execute(query.order_by(StudySession.date)).scalars().all()

def count_by_module(sessions):
    """ Zählt Sessioms pro Modul für die Seitenleiste, alphabetisch sortiert """
    counts = Counter(s.module for s in sessions)
    return sorted(counts.items(), key=lambda item: item[0].name)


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

