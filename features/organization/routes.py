from datetime import datetime

from flask import Blueprint, redirect, render_template, url_for

from db import db
from features.discovery.services import count_participants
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

    if form.validate_on_submit():
        module_id = db.session.scalar(
            db.select(Module.id).where(Module.name == form.module.data)
        )
        if module_id is None:
            form.module.errors.append("Bitte ein gültiges Modul auswählen.")
            return render_template('create_session.html', form=form, modules=modules)

        session_dt = datetime.combine(form.date.data, form.time.data)
        if session_dt <= datetime.now():
            form.date.errors.append("Das Datum und die Uhrzeit müssen in der Zukunft liegen.")
            return render_template('create_session.html', form=form, modules=modules)


        study_session = StudySession(
            title=form.title.data,
            description=form.description.data,
            date=datetime.combine(form.date.data, form.time.data),
            organizer_id=current_user().id,
            location=form.location.data,
            format=form.format.data,
            module_id=module_id,
            max_participants=form.max_participants.data,
        )
        db.session.add(study_session)
        db.session.commit()

        return redirect(url_for("organization.organized_sessions"))
        
    return render_template('create_session.html', form=form, modules=modules)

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
        now=datetime.now(),
        count_participants=count_participants,
    )

@bp.post("/meine-sessions/organisiert/<int:session_id>/cancel")
def cancel_session(session_id):
    user = current_user()
    session = db.session.get(StudySession, session_id)
    now = datetime.now()

    if (
        session is None
        or session.organizer_id != user.id
        or session.cancelled_at is not None
        or session.date <= now
    ):
        return redirect(url_for("organization.organized_sessions"))

    session.cancelled_at = now
    db.session.commit()

    return redirect(url_for("organization.organized_sessions"))