from db import db

participation = db.Table(
    "participation",
    db.Column("user_id", db.Integer, db.ForeignKey("user.id"), primary_key=True),
    db.Column("study_session_id", db.Integer, db.ForeignKey("study_session.id"), primary_key=True),
)