from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db(app):
    db.init_app(app)

    from features.identity.models import User
    from features.identity.demo import seed_demo_users
    from features.organization.models import StudySession, Module
    from features.participation.models import participation

    with app.app_context():
        db.create_all()
        seed_demo_users()
