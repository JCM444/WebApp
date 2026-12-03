from flask import Blueprint, render_template

bp = Blueprint('participation', __name__, template_folder="templates")

@bp.get("/meine-sessions")
def my_sessions():
    return render_template("participation/my_sessions.html")