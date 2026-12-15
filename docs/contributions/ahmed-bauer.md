[← Contributors](README.md)

# Ahmed Bauer

## Meta-Goals

### Target grade

1,0

### Personal goals

- Erfahrungen in Python, Flask und SQLAlchemy sammeln.
- Kenntnisse in Softwarearchitektur vertiefen und technische Entscheidungen nachvollziehbar dokumentieren.
- Lernen, wie man durch Product Discovery die Nutzerbedürfnisse analysiert und daraus passende Lösungen erstellt.
- Den Entwicklungsprozess von Anfang an bis hin zur funktionsfähigen Webanwendung durchlaufen.

---

## Eidesstattliche Erklärung

**Ahmed Bauer, Matrikelnr.: 77202733105**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

### Authentifizierung und Benutzerverwaltung

Meine Ownership umfasst die Authentifizierung sowie Benutzerverwaktung bei Study Circle. User können sich mithilfe von Studid über den HWR-Login anmelden, ein Profil erstellen und auf geschützte Funktionen zugreifen.

### Feature-Walkthrough

**Anmeldung:** Study Circle öffnen, den Anmelden button klicken und auf Studid die HWR auswählen. Studid leitet zum SSO der ausgewählten Hochschule weiter. Nach erfolgreicher Anmeldung gelangen Bestehnde nutzer wieder auf die Startseite. Neue Nutzer sehen vorerst die Registrierungsseite.

**Registrierung:** Bei der erstmaligen Anmeldung wird ein Anzeigename abgefragt und ein Datensatz in der SQLite-Datenbank angelegt. Danach wird der Nutzer ebenfalls zur Startseite weitergeleitet.

**Profil:** Über die Navbar das Profil aufrufen, den Anzeigenamen ändern, speichern.

**Abmeldung:** Im Profil auf „Abmelden" klicken. Danach leitet der Aufruf eines geschützten Bereichs zur Anmeldung weiter.

**Demo-Login:** Alternativ kann man auf der Login-Seite Sarah oder Johannes auswählen, um ohne HWR-Account auf die geschützten Funktionen zuzugreifen.

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| *15.–23.11.:* Recherche zur Hochschulprüfung gegen Fake-Accounts, Studid im Team vorgestellt, DD-00 nach erfolgreichem Test am 23.11. auf „Decided" gesetzt | [DD-00](../design-decisions/dd-00.md), [25eeee3](https://github.com/JCM444/WebApp/commit/25eeee3) | [Studid](https://studid.io/guide), ChatGPT |
| *19.–22.11.:* Studid-Anbindung mit Login-, Callback- und Logout-Routen; Prüfung des Identity Providers, sodass nur HWR-Angehörige sich anmelden können | [c6e643f](https://github.com/JCM444/WebApp/commit/c6e643f), [2e050d3](https://github.com/JCM444/WebApp/commit/2e050d3), [1f2df48](https://github.com/JCM444/WebApp/commit/1f2df48), [b2f2e18](https://github.com/JCM444/WebApp/commit/b2f2e18) | [Studid API](https://api.studid.io/docs), Flask: [Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), [Sessions](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), [Request-Daten](https://flask.palletsprojects.com/en/stable/quickstart/#accessing-request-data), [Redirects und Fehler](https://flask.palletsprojects.com/en/stable/quickstart/#redirects-and-errors) |
| *19.–22.11.:* Benutzermodell, Registrierung und Bearbeitung des Anzeigenamens | [20f2e9a](https://github.com/JCM444/WebApp/commit/20f2e9a), [bf3e166](https://github.com/JCM444/WebApp/commit/bf3e166), [e03fb81](https://github.com/JCM444/WebApp/commit/e03fb81) | Moduledocumentation, [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/en/stable/models/), Flask: [HTTP-Methoden](https://flask.palletsprojects.com/en/stable/quickstart/#http-methods) |
| *22.–23.11.:* Jinja-Makro für Formularfelder nach Einarbeitung in WTForms und Bootstrap-Flask wieder entfernt, Umstellung auf WTForms | [3db4e0f](https://github.com/JCM444/WebApp/commit/3db4e0f), [a293d25](https://github.com/JCM444/WebApp/commit/a293d25) | WTForms: [Fields](https://wtforms.readthedocs.io/en/stable/fields/), [Validators](https://wtforms.readthedocs.io/en/stable/validators/); Bootstrap-Flask: [render_form](https://bootstrap-flask.readthedocs.io/en/stable/macros/#render-form) |
| *22.–23.11.:* Authentifizierungs-Flag entfernt (Login-Zustand über die User-ID), Prüfung zentral in `current_user()` und `login_user()`, Nutzung dem Team erklärt | [5573400](https://github.com/JCM444/WebApp/commit/5573400), [a0dcf25](https://github.com/JCM444/WebApp/commit/a0dcf25), [6783beb](https://github.com/JCM444/WebApp/commit/6783beb), [aa43057](https://github.com/JCM444/WebApp/commit/aa43057) | Flask: [Sessions](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), [before_request](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request) |
| *26.11.:* CSRF-Schutz nach der Vorlesung global statt pro Feature aktiviert | [b1e36d6](https://github.com/JCM444/WebApp/commit/b1e36d6) | Vorlesung |
| *07.12.:* Demo-Login mit den Personas Johannes und Sarah, Demo-Benutzer werden beim Start angelegt; Fehlerbehandlung der Studid-API erweitert | [a7a8ad2](https://github.com/JCM444/WebApp/commit/a7a8ad2), [de952f8](https://github.com/JCM444/WebApp/commit/de952f8) | Projektanforderungen, [Studid Error Handling](https://studid.io/guide#error-handling) |

---

## Portfolio Ownership

Ich habe Portfolio D in unserem Team übernommen.

| Portfolio Task | Proof |
| :-- | :-- |
| **Product Rules** | |
| Identify shared product rules | [Product Rules](../02-product-rules.md), [e4b615b](https://github.com/JCM444/WebApp/commit/e4b615b), [DD-00](../design-decisions/dd-00.md) |
| | *15.12.:* Obergrenze 15 Teilnehmer ergänzt ([e827980](https://github.com/JCM444/WebApp/commit/e827980)), deckt sich mit dem Formular (`NumberRange(min=2, max=15)`). |
| Integrate domain behavior | *14.12.:* Implementierung gegen die Product Rules geprüft; fehlende Validierungen identifiziert: Mindestteilnehmerzahl 2 (Formular erlaubte 1), Startzeit bei Erstellung in der Zukunft, Absagen nur vor Beginn und nur wenn icht bereits abgesagt, Organisator zählt als Teilnehmerplatz |
| | Umsetzung durch Teammitglieder: Johannes ([520329c](https://github.com/JCM444/WebApp/commit/520329c)), Helen ([c0e7814](https://github.com/JCM444/WebApp/commit/c0e7814), [6a09dd9](https://github.com/JCM444/WebApp/commit/6a09dd9)) |
| Align HTML and API behavior | *15.12.:* `/api/me/sessions` ([DD-07](../design-decisions/dd-07.md))  |
| **Documentation Quality** | |
| Maintain documentation structure | [DD-Übersicht](../design-decisions/README.md) ([b5c6904](https://github.com/JCM444/WebApp/commit/b5c6904)) |
| Coordinate documentation quality | [Data Model](../03-data-model.md) ([5e0c26e](https://github.com/JCM444/WebApp/commit/5e0c26e)); *15.12.:* gegen die Models abgeglichen, keine Abweichungen |
| | *15.12.:* [Value Proposition](../01-value-proposition.md) gegen die Implementierung geprüft. Abweichungen: Sessions sind für alle angemeldeten Nutzer sichtbar, nicht nur für Studierende des Moduls |
| Review design decisions | *15.12.:* Befunde: [DD-05](../design-decisions/dd-05.md) trägt die Überschrift „04“, [DD-06](../design-decisions/dd-06.md) fehlt in der [DD-Übersicht](../design-decisions/README.md). Jakob (Lead beider DDs) darüber informiert. |
| | *15.12.:* DD-05 und DD-06 von Jakob korrigiert ([34b74da](https://github.com/JCM444/WebApp/commit/34b74da)). |
| Verify contribution documentation | *15.12.:* Contributor-Dateien geprüft. Helen: Rücklink ergänzt ([c278506](https://github.com/JCM444/WebApp/commit/c278506))|
| **Repository Delivery** | |
| Coordinate release identification |  |
| Verify readme instructions | [Root-README](../../README.md) ([021fd74](https://github.com/JCM444/WebApp/commit/021fd74)) |
| | *15.12.:* Setup auf von frischem Git clone getestet (macOS, Python 3.12.11): `venv` und `pip install -r requirements.txt` fehlerfrei, `/` und `/login` antworten mit 200. |

### Weitere Beiträge

- *02.–10.11.:* Need Finding mit Google-Forms-Umfrage (54 gültige Antworten, [Ergebnisse](../assets/csv/Umfrage%20Nachhilfe.csv)); nach dem Feedback zum ersten Assignment Fokuswechsel von SkillSwap auf StudyCircle ([Value Proposition](../01-value-proposition.md)); Wireframes ([9064d68](https://github.com/JCM444/WebApp/commit/9064d68)) zu Mockups überarbeitet ([339f0d7](https://github.com/JCM444/WebApp/commit/339f0d7)).
- *16.–18.11.:* Grundlayout mit Navigation und CSS ([a0b0aec](https://github.com/JCM444/WebApp/commit/a0b0aec)), Aufteilung der App in Flask Blueprints je vertical feature ([31769fb](https://github.com/JCM444/WebApp/commit/31769fb)); Nutzung dem Team erklärt.
- *10.–11.12.:* Beschaffung der HWR-Moduldaten für Helens Session-Erstellung per Python-Skript ([3132951](https://github.com/JCM444/WebApp/commit/3132951), [DD-03](../design-decisions/dd-03.md), AI #07).
- *11.–14.12.:* Active State der Navbar ([18821df](https://github.com/JCM444/WebApp/commit/18821df)), „Demnächst" mit den drei nächsten Lernsessions auf der Startseite ([cdf5dca](https://github.com/JCM444/WebApp/commit/cdf5dca)), Button-Größen ([5ffd7b6](https://github.com/JCM444/WebApp/commit/5ffd7b6)).
- *15.12.:* Fehlerseiten für HTTP-Fehler: gemeinsamer Handler in `app.py` und das Template `error.html`, deutsche Titel für 403, 404, 500 und 502 ([19cf80c](https://github.com/JCM444/WebApp/commit/19cf80c)

---

## Design Decisions that I led

- [00: Wie verifizieren wir die Hochschulzugehörigkeit?](../design-decisions/dd-00.md)
- [03: Wie erhalten und integrieren wir die Moduldaten der HWR Berlin?](../design-decisions/dd-03.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | Ideenfindung | Ursprüngliche Produktidee SkillSwap | „Ich brauche eine Idee für meine Webapp in fullstack“ – Brainstorming möglicher Plattformideen. |
| 02 | ChatGPT | Recherche zur Hochschulauthentifizierung | DD-00 | Vergleich verschiedener Lösungsansätze. |
| 03 | ChatGPT | Einarbeitung in die Studid-API | DD-00, `studid.py` | „zeig mir für studid die rest endpoints die ich für den eine vollständigen login brauche“ – Identifikation der benötigten API-Endpunkte und Erklärung ihrer Verwendung. |
| 04 | ChatGPT | Einarbeitung in Flask und SQLAlchemy | `app.py`, `features/identity/` | Erklärungen zur Aufteilung der Anwendung und der Verantwortung einzelner Dateien; Erklärungen und Codebeispiele zum Anlegen und Abfragen von Benutzern. |
| 05 | ChatGPT | Formularverarbeitung und CSRF | `forms.py` | „sollten wir dafür schon wtforms verwenden?“ – Erklärungen zur Formularverarbeitung mit WTForms und zum CSRF-Schutz. |
| 06 | ChatGPT | Konzeption und Überprüfung des Demo-Logins | `demo.py`, `routes.py`, `db.py` | „lass uns über die demo logins sprechen. die user sollen fest in der db stehen“; „sollten wir das vlt als sql command hinterlegen im repo?“ – Diskussion verschiedener Möglichkeiten zur Initialisierung der Demo-Nutzer. |
| 07 | Codex | Beschaffung der HWR-Moduldaten | `scripts/fetch_hwr_modules.py`, `hwr_modules.sql` | „Schreib ein einfaches Python-Skript, das alle öffentlich gelisteten Lehrangebote der HWR Berlin fürs WiSe 2026/27 aus S.A.M. abruft. Erzeuge daraus eine SQL-Datei, die jeden Modulnamen einmal in die bestehende Tabelle module einfügt.“ – Agentische Erstellung eines Skripts zum Auslesen und Bereinigen der HWR-Moduldaten aus S.A.M. Nach vorheriger Absprache mit dem Dozenten. |
