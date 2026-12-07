from db import db
from .models import User

DEMO_USERS = {
    "johannes": "Johannes",
    "sarah": "Sarah",
}


def get_demo_user(key):
    if key not in DEMO_USERS:
        return None

    return db.session.execute(
        db.select(User).filter_by(auth_identifier="demo:" + key)
    ).scalar_one_or_none()


def seed_demo_users():
    for key, name in DEMO_USERS.items():
        if get_demo_user(key) is None:
            db.session.add(User(auth_identifier="demo:" + key, display_name=name))

    db.session.commit()
