from datetime import datetime
from db import db
from features.organization.models import StudySession

def get_all_sessions():
    """Alle kommenden, nicht abgesagten Sessions, nach Datum sortiert."""
    return db.session.execute(
        db.select(StudySession)
        .where(StudySession.cancelled_at.is_(None))
        .where(StudySession.date >= datetime.now())
        .order_by(StudySession.date)
    ).scalars().all()