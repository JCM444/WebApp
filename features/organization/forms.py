from flask_wtf import FlaskForm
from wtforms import DateField, IntegerField, SelectField, StringField, SubmitField, TimeField
from wtforms.validators import DataRequired, Length, NumberRange
from datetime import date, time


class CreateSessionForm(FlaskForm):
    module = SelectField(
        "Modul",
        choices=[],
        validators=[DataRequired()],
    )
    title = StringField(
        "Titel",
        validators=[DataRequired(), Length(max=100)],
        render_kw={"placeholder": "z.B. Python: Schleifen und Funktionen"},
    )
    description = StringField(
        "Beschreibung",
        validators=[DataRequired(), Length(max=500, min=15)],
        render_kw={
            "placeholder": "Mind. 15 Zeichen, z.B. Wir lernen gemeinsam die Grundlagen von Python und üben an Beispielen.",
        },
    )
    date = DateField("Datum", default=date.today, validators=[DataRequired()])
    time = TimeField("Uhrzeit", default=time(11, 0), validators=[DataRequired()])
    location = StringField(
        "Ort",
        validators=[DataRequired(), Length(max=200)],
        render_kw={"placeholder": "z.B. Raum 101, Gebäude A"},
    )
    format = SelectField(
        "Format", 
        validators=[DataRequired()],
        choices=[("Vor Ort", "Vor Ort"), ("Online", "Online")],
    )
    max_participants = IntegerField(
        "Maximale Teilnehmerzahl",
        validators=[DataRequired(), NumberRange(min=1, max=15)],
        render_kw={"min": 1, "max": 15, "placeholder": "z.B. 10"},
    )
    submit = SubmitField("Speichern")
