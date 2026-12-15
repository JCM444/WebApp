[← Contributors](README.md)

# Helen Wolf README

**Zielnote:** 1,0

**Meine Lernziele:**
- Die Programmiersprache Python lernen und nutzen.
- Mit Github arbeiten, sowie die Zusammenarbeit im Team durch Git-Workflows nachzuvollziehen.
- Product Discovery mit Design Thinking anwenden und zur Problemlösung nutzen.

---

## Eidesstattliche Erklärung

**Helen Wolf, Matrikelnr.: 77205492437**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Mein Feature: Lernsessions organisieren

Ich war dafür zuständig, dass Studierende bei Study Circle eigene Lernsessions anlegen, verwalten und absagen können. 

### Was ich implementiert habe:
1. Neue Session alegen: Im Menü auf Organisieren klicken, beim Modul die ersten Buchstaben eingeben und aus der datalist eine Vorschlag auswählen, die restlichen Felder ausfüllen und speichern.
2. Eingaben testen: Wenn man ein Modul eingibt, was es gar nicht gibt oder ein Datum in der Vergangenheit auswählt, lässt sich das Formular nicht speichern und zeigt eine Fehlermeldung.
3. Eigene Sessions ansehen: Nach dem Speichern landet man direkt unter 'Meine Sessions - Von mir organisiert'. Dort sieht man Modul, Termin, Format, belegte Plätze und den aktuellen Status (ob es geplant, abgesagt oder vergangen ist).
4. Session absagen: Bei zukünftigen geplanten Sessions gibt es den Button 'Absagen'. Nach dem Klick ändert sich der Status auf 'Abgesagt', der Eintrag bleibt aber.

| Activities | git commits | Sources used |
|---|---|---|
| Blueprint organization + erste Sessionroute angelegt | [`3528044`](https://github.com/JCM444/WebApp/commit/3528044) | [Flask Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/) |
| Datenbankanbindung mit SQLAlchemy | [`15e0299`](https://github.com/JCM444/WebApp/commit/15e0299), [`622c083`](https://github.com/JCM444/WebApp/commit/622c083), [`8932db2`](https://github.com/JCM444/WebApp/commit/8932db2), [DD-01](../design-decisions/dd-01.md) | [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/en/stable/models/), [Kursunterlagen SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html) |
| Formular und Route zum Erstellen neuer Lernsessions | [`979835c`](https://github.com/JCM444/WebApp/commit/979835c), [`3e72e22`](https://github.com/JCM444/WebApp/commit/3e72e22), [forms.py](../../features/organization/forms.py), [routes.py](../../features/organization/routes.py) | WTForms ([Fields](https://wtforms.readthedocs.io/en/stable/fields/), [Validators](https://wtforms.readthedocs.io/en/stable/validators/)) |
| datalist statt select | [`a12b34b`](https://github.com/JCM444/WebApp/commit/a12b34b), [DD-04](../design-decisions/dd-04.md), [create_session.html](../../features/organization/templates/create_session.html) | [MDN datalist](https://developer.mozilla.org/de/docs/Web/HTML/Reference/Elements/datalist), [MDN select](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select) |
| Tabs in „Meine Sessions“, Übersicht „Von mir organisiert“ & Absage-Funktion | [`a7df922`](https://github.com/JCM444/WebApp/commit/a7df922), [`8932db2`](https://github.com/JCM444/WebApp/commit/8932db2), [`a31da66`](https://github.com/JCM444/WebApp/commit/a31da66), [organized_sessions.html](../../features/organization/templates/organized_sessions.html), [my_sessions_layout.html](../../templates/my_sessions_layout.html) | |
| Product Rules, Spalten-Layout und Statusanzeige | [`c0e7814`](https://github.com/JCM444/WebApp/commit/c0e7814), [`5bdb548`](https://github.com/JCM444/WebApp/commit/5bdb548), [`6a09dd9`](https://github.com/JCM444/WebApp/commit/6a09dd9), [`ef90903`](https://github.com/JCM444/WebApp/commit/ef90903) | [Product Rules](../02-product-rules.md) |

---

## Portfolio Ownership

Ich habe Portfolio B (App Scope, Data Integration) in unserem vierer Team übernommen.

| Portfolio Task | Proof |
|---|---|
| App Scope | |
| Umfang und Value Proposition (Finden, Organisieren, Teilnehmen) | [Value Proposition](../01-value-proposition.md) |
| Umsetzung der Product Rules im eigenen Feature | [Product Rules](../02-product-rules.md), [`c0e7814`](https://github.com/JCM444/WebApp/commit/c0e7814), [`6a09dd9`](https://github.com/JCM444/WebApp/commit/6a09dd9) |
| Tabs in 'Meine Sessions', 5 Spalten Layout, Label | [`a7df922`](https://github.com/JCM444/WebApp/commit/a7df922), [`ef90903`](https://github.com/JCM444/WebApp/commit/ef90903), [`3e72e22`](https://github.com/JCM444/WebApp/commit/3e72e22) |
| Data Integration | |
| Zentrale SQLAlchemy Datenbankinstanz für alle Features | [db.py](../../db.py), [`dfa3dbf`](https://github.com/JCM444/WebApp/commit/dfa3dbf), [DD-01](../design-decisions/dd-01.md) |
| Datenmodell und Beziehungen zwischen Features dokumentieren | [docs/03-data-model.md](../03-data-model.md), [`5e0c26e`](https://github.com/JCM444/WebApp/commit/5e0c26e) |
| Entitäten verknüpfen und Datenbankschema aktualisieren | [`622c083`](https://github.com/JCM444/WebApp/commit/622c083), [`8932db2`](https://github.com/JCM444/WebApp/commit/8932db2), [`a1cfe58`](https://github.com/JCM444/WebApp/commit/a1cfe58) |
| HWR Moduldaten in Formular integriert | [`a12b34b`](https://github.com/JCM444/WebApp/commit/a12b34b), [DD-04](../design-decisions/dd-04.md) |

---

## Meine Design Decisions
- [DD-01: Wie binden wir die relationale Datenbank an? Rohes SQL vs. SQLAlchemy](../design-decisions/dd-01.md)
- [DD-04: Auswahl von HWR-Modulen bei der Session-Erstellung](../design-decisions/dd-04.md)

---

## Einsatz von KI

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| --- | --- | --- | --- | --- |
| 01 | Gemini | Entscheidung zwischen SQL und SQLAlchemy | DD-01, models.py | "Was sind die Vor und Nachteile zwischen direkter Nutzung von SQL oder SQLAlchemy? |
| 02| Gemini | Problem wegen des selects bei Modulauswahl | create_session.html | "Was sind die Optionen statt eines selects in HTML?" |
| 03 | Gemini | Problem bei einer if-Abfrage, damit man keine Sessions absagen kann, die in der Vergangenheit liegen | routes.py | "Gibt es eine Möglichkeit in Python das man Termine die in der Vergangenheit liegen nicht mehr absagen braucht also man sollte Termine nur absagen können wenn Datum und Uhrzeit in der Zukunft liegen?" |


