from datetime import datetime

from flask import Blueprint, redirect, render_template, url_for

from db import db
from features.identity.auth import current_user
from .forms import CreateSessionForm
from .models import Module, StudySession

bp = Blueprint('organization', __name__, template_folder='templates')

@bp.route('/create', methods=["GET", "POST"])
def create_session():
    form = CreateSessionForm()
    modules = db.session.scalars(
        db.select(Module).order_by(Module.name)
    ).all()
    form.module.choices = [("", "Bitte Modul wählen")] + [
        (str(module.id), module.name)
        for module in modules
    ]

    if form.validate_on_submit():
        study_session = StudySession(
            title=form.title.data,
            description=form.description.data,
            date=datetime.combine(form.date.data, form.time.data),
            organizer_id=current_user().id,
            location=form.location.data,
            format=form.format.data,
            module_id=int(form.module.data),
            max_participants=form.max_participants.data,
        )
        db.session.add(study_session)
        db.session.commit()

        return redirect(url_for("organization.create_session"))
        
    return render_template('create_session.html', form=form)

@bp.get("/meine-sessions/organisiert")
def organized_sessions():
    user = current_user()
    sessions = db.session.scalars(
        db.select(StudySession)
        .where(StudySession.organizer_id == user.id)
        .order_by(StudySession.date.desc())
    ).all()

    return render_template(
        "organized_sessions.html",
        active_tab="organized",
        sessions=sessions,
    )

@bp.post("/meine-sessions/organisiert/<int:session_id>/cancel")
def cancel_session(session_id):
    user = current_user()
    session = db.session.get(StudySession, session_id)

    if session is None or session.organizer_id != user.id:
        return redirect(url_for("organization.organized_sessions"))

    session.cancelled_at = datetime.now()
    db.session.commit()

    return redirect(url_for("organization.organized_sessions"))