from flask import Flask, render_template
from flask_bootstrap import Bootstrap5
from flask_wtf import CSRFProtect
from werkzeug.exceptions import HTTPException
from db import init_db
from filters import german_date

from features.identity.routes import bp as identity_bp
from features.identity.auth import require_login, current_user
from features.discovery.routes import bp as discovery_bp
from features.organization.routes import bp as organization_bp
from features.participation.routes import bp as participation_bp
from features.discovery.services import get_all_sessions, count_participants

app = Flask(__name__)
app.add_template_filter(german_date)
Bootstrap5(app)
CSRFProtect(app)

app.config.from_mapping(
    SECRET_KEY = 'secret_key_just_for_dev_environment',
    SQLALCHEMY_DATABASE_URI = 'sqlite:///app.db',
)

init_db(app)

app.register_blueprint(identity_bp)
app.register_blueprint(discovery_bp)
app.register_blueprint(organization_bp)
app.register_blueprint(participation_bp)

app.before_request(require_login)

ERROR_TITLES = {
    403: "Kein Zugriff",
    404: "Seite nicht gefunden",
    500: "Etwas ist schiefgelaufen",
    502: "Dienst nicht erreichbar",
}

@app.errorhandler(HTTPException)
def error_page(error):
    title = ERROR_TITLES.get(error.code, error.name)
    return render_template("error.html", code=error.code, title=title, text=error.description), error.code

@app.route('/')
def index():
    sessions = []
    if current_user():
        sessions = get_all_sessions()[:3]
    return render_template("index.html", sessions=sessions, count_participants=count_participants)
