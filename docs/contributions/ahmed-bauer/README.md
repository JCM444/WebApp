# Ahmed Bauer

Mein Tagebuch: [tagebuch.md](tagebuch.md)

## Meta-Goals

### Zielnote

1,0

### Persönliche Lernziele

- Erfahrungen in Python, Flask und SQLAlchemy sammeln und neue Technologien lernen.
- Kenntnisse in Softwarearchitektur vertiefen und technische Entscheidungen nachvollziehbar dokumentieren.
- Lernen, wie man durch Product Discovery echte Nutzerbedürfnisse erkennt und daraus passende Lösungen entwickelt.
- Den gesamten Entwicklungsprozess von der ersten Idee bis zur funktionsfähigen Webanwendung durchlaufen.

---

## Vertical Feature Ownership

### Feature D – Authentifizierung und Benutzerverwaltung

Ich verantworte die Authentifizierung und Benutzerverwaltung von Study Circle. Nutzer können sich über ihre bestehende Hochschulidentität anmelden, ein Profil erstellen und auf die geschützten Funktionen der Anwendung zugreifen.

### Feature-Walkthrough

**Anmeldung:** Study Circle öffnen, die Anmeldung über Studid auswählen und über das SSO der HWR Berlin anmelden. Bestehende Nutzer gelangen direkt zur Startseite, neue Nutzer werden zunächst zur Registrierung weitergeleitet.

**Registrierung:** Bei der erstmaligen Anmeldung wird ein Anzeigename abgefragt und ein Datensatz in der SQLite-Datenbank angelegt. Danach gelangt der Nutzer zur Startseite.

**Profil:** Über die Navigation das Profil aufrufen, den Anzeigenamen ändern, speichern und prüfen, ob er angezeigt wird.

**Abmeldung:** Über die Navigation das Profil aufrufen und dort „Abmelden" auswählen. Der Aufruf eines geschützten Bereichs leitet danach zur Anmeldung weiter.

**Demo-Login:** Alternativ kann auf der Login-Seite Sarah oder Johannes ausgewählt werden, um ohne HWR-Account auf die geschützten Funktionen zuzugreifen.

### Nachweise

| Activities | Proof | Sources used |
|---|---|---|
| Recherche zur Hochschulauthentifizierung | [DD-00](../../design-decisions/dd-00.md) | [Studid](https://studid.io/guide), ChatGPT |
| Implementierung der Studid-Anbindung | [Tagebuch – 19.–22.11.](tagebuch.md) | [Studid API](https://api.studid.io/docs), Flask: [Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), [Sessions](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), [Request-Daten](https://flask.palletsprojects.com/en/stable/quickstart/#accessing-request-data), [Redirects und Fehler](https://flask.palletsprojects.com/en/stable/quickstart/#redirects-and-errors) |
| Benutzerverwaltung | [Tagebuch – 19.–22.11.](tagebuch.md) | Vorlesungsunterlagen, [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/en/stable/models/), Flask: [HTTP-Methoden](https://flask.palletsprojects.com/en/stable/quickstart/#http-methods) |
| Formularverarbeitung | [Tagebuch – 22.–23.11.](tagebuch.md) | WTForms: [Fields](https://wtforms.readthedocs.io/en/stable/fields/), [Validators](https://wtforms.readthedocs.io/en/stable/validators/); Bootstrap-Flask: [render_form](https://bootstrap-flask.readthedocs.io/en/stable/macros/#render-form) |
| Authentifizierungslogik | [Tagebuch – 22.–23.11.](tagebuch.md) | Flask: [Sessions](https://flask.palletsprojects.com/en/stable/quickstart/#sessions), [before_request](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request) |
| CSRF-Schutz | [Tagebuch – 26.11.](tagebuch.md) | Vorlesungsunterlagen |
| Demo-Login mit automatischer Initialisierung und Fehlerbehandlung | [Tagebuch – 07.12.](tagebuch.md) | Projektanforderungen, [Studid Error Handling](https://studid.io/guide#error-handling) |

---

## Portfolio Ownership

Ich habe Portfolio **D** in unserem Team übernommen.

| Portfolio Task | Proof |
|---|---|
| **Product Rules** | |
| Identify shared product rules | [Product Rules](../../02-product-rules.md), [e4b615b](https://github.com/JCM444/WebApp/commit/e4b615b), [DD-00](../../design-decisions/dd-00.md) |
| Integrate domain behavior | [Tagebuch – 14.12.](tagebuch.md); Umsetzung durch Teammitglieder: Johannes ([520329c](https://github.com/JCM444/WebApp/commit/520329c)), Helen ([c0e7814](https://github.com/JCM444/WebApp/commit/c0e7814), [6a09dd9](https://github.com/JCM444/WebApp/commit/6a09dd9)) |
| Align HTML and API behavior | Noch ausstehend: Prüfung nach Fertigstellung der REST-API |
| **Documentation Quality** | |
| Maintain documentation structure | [DD-Übersicht](../../design-decisions/README.md), [Root-README](../../../README.md) ([021fd74](https://github.com/JCM444/WebApp/commit/021fd74)) |
| Coordinate documentation quality | Noch ausstehend: Tagebucheintrag zu Datenmodell, README und Dokumentationsstruktur |
| Review design decisions | Noch ausstehend: Reviews der Design Decisions der Teammitglieder |
| Verify contribution documentation | Noch ausstehend: Prüfung der persönlichen READMEs |
| **Repository Delivery** | |
| Coordinate release identification | Noch ausstehend: finaler Abgabe-Commit |
| Verify readme instructions | [Root-README](../../../README.md) ([021fd74](https://github.com/JCM444/WebApp/commit/021fd74)); Noch ausstehend: Installationstest |

### Weitere Beiträge

- Need Finding und Erstellung der UI-Mockups ([Tagebuch – 02.–10.11.](tagebuch.md)).
- Aufbau der gemeinsamen Anwendungsstruktur, des Layouts und der Navigation ([Tagebuch – 16.–18.11.](tagebuch.md), [Tagebuch – 11.–14.12.](tagebuch.md)).
- Beschaffung und Integration der HWR-Moduldaten ([Tagebuch – 10.–11.12.](tagebuch.md), [DD-03](../../design-decisions/dd-03.md)).
- Integration kommender Lernsessions auf der Startseite ([Tagebuch – 11.–14.12.](tagebuch.md)).

---

## Design Decisions that I led

- [DD-00](../../design-decisions/dd-00.md)
- [DD-03](../../design-decisions/dd-03.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections | Remarks, Procedure, Prompts |
|---|---|---|---|---|
| 01 | ChatGPT | Recherche zur Hochschulauthentifizierung | DD-00 | Recherche nach Möglichkeiten zur Verifizierung der Hochschulzugehörigkeit. |
| 02 | ChatGPT | Einarbeitung in Flask | Identity | Erklärungen zu Framework-Funktionalitäten und technischen Konzepten. |
| 03 | Codex | Beschaffung der HWR-Moduldaten | `scripts/fetch_hwr_modules.py`, `hwr_modules.sql` | Erstellung des Hilfsskripts nach Rücksprache mit dem Dozenten. |

---

## Persönliche Reflexion

Da ich beruflich hauptsächlich mit PHP und Svelte arbeite, war es für mich interessant, eine Webanwendung mit Python und Flask zu entwickeln. Insbesondere fand ich interessant, wie einfach sich kleinere Webanwendungen durch serverseitiges Rendering umsetzen lassen, ohne ein separates Frontend entwickeln zu müssen.

Im Bereich Product Discovery habe ich gelernt, wie wichtig es ist, die eigenen Annahmen über die Bedürfnisse der Nutzer zu überprüfen. Anhand unserer Umfrage und des Feedbacks zum ersten Assignment haben wir unsere ursprüngliche Produktidee weiterentwickelt und den Funktionsumfang entsprechend angepasst.

Bei einem weiteren Projekt dieser Art würde ich die featureübergreifenden Geschäftsregeln bereits zu Beginn gemeinsam definieren, meine Portfolio-Verantwortung von Beginn an aktiver wahrnehmen und meine Tätigkeiten kontinuierlich dokumentieren. Meine zu Beginn des Projekts formulierten persönlichen Lernziele sehe ich als erreicht an.
