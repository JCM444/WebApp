# Ahmed Bauer Tagebuch

## Ende Oktober – Teamfindung und Produktideen

Da wir uns aus früheren Projekten bereits kannten haben wir uns als Team zusammengefunden. Die erste Idee, eine Jobbörse für den AStA, haben wir wegen des Abstimmungsaufwands und der Schwierigkeiten beim need finding verworfen.

## 02.–10.11.2026 – Need Finding, Produktentwicklung und Mockups

Für das Need Finding habe ich eine Umfrage mit Google Forms erstellt, die zeigen sollte, wie Studierende mit Verständnisproblemen umgehen und wann sie menschliche Hilfe gegenüber KI bevorzugen. Wir haben 54 gültige Antworten ausgewertet.

Das Feedback zum ersten Assignment zeigte Schwächen bei der Glaubwürdigkeit der Value Proposition, der empirischen Grundlage der Personas und der Ausgestaltung von Supply und Demand Side. Daraufhin haben wir den Fokus von SkillSwap auf StudyCircle geändert. Meine zuvor erstellten Wireframes habe ich zu Mockups überarbeitet, die die zentralen Funktionen und Nutzerwege visualisieren.

**Nachweise:** [Umfrageergebnisse](../../assets/csv/Umfrage%20Nachhilfe.csv), [Value Proposition](../../01-value-proposition.md), [Wireframes](https://github.com/JCM444/WebApp/commit/9064d68), [Mockups](https://github.com/JCM444/WebApp/commit/339f0d7)

## 15.–23.11.2026 – Evaluation der Hochschulauthentifizierung und DD-00

Da sich die Anwendung nur an Studierende der HWR richtet, wollte ich die Hochschulzugehörigkeit bei der Anmeldung prüfen, um Fake-Accounts zu vermeiden und Vertrauen zwischen den Nutzern zu schaffen. Bei der Recherche zu einer direkten SSO-Integration der HWR bin ich durch Gespräche mit ChatGPT auf Studid gestoßen, habe es dem Team vorgestellt und die Optionen in DD-00 festgehalten.

Ein erster API-Test war erfolgreich, allerdings übermittelt die HWR keinen Studierendenstatus. Nach dem erfolgreichen Test mit dem HWR-SSO habe ich DD-00 am 23.11. auf „Decided" gesetzt. Zudem habe ich auf Basis der Dokumentationsvorlage die zentrale Übersicht der Design Decisions angelegt.

**Nachweise:** [DD-00](../../design-decisions/dd-00.md), [Anlage von DD-00](https://github.com/JCM444/WebApp/commit/25eeee3), [DD-Übersicht](https://github.com/JCM444/WebApp/commit/b5c6904), [Entscheidung in DD-00](https://github.com/JCM444/WebApp/commit/1d5db5c)

## 16.–18.11.2026 – Vorbereitung der Codebase

Als gemeinsame Grundlage für die Features meiner Teammitglieder habe ich ein Grundlayout mit Navigation, zentralem CSS und einer ersten Login-Seite erstellt.

Da wir alle an derselben Codebase arbeiten, habe ich die Anwendung früh in vertikale Features aufgeteilt um Merge Konflikte zu minimieren: Die Routen und die Zugriffskontrolle aus `app.py` habe ich in Flask Blueprints ausgelagert, beginnend mit Identity, die anderen Features folgten nach demselben Muster. Das beugt Merge-Konflikten vor und ermöglicht modulare und parallele Entwicklung. Meinen Teammitgliedern habe ich erklärt, wie sie ihre Features integrieren.

**Nachweise:** [Grundlayout](https://github.com/JCM444/WebApp/commit/a0b0aec), [Aufteilung in vertikale Features](https://github.com/JCM444/WebApp/commit/31769fb)

## 19.–22.11.2026 – Studid-Anbindung und Benutzerverwaltung

Ich habe die Kommunikation mit der Studid-API sowie die Routen für Login, Callback und Logout implementiert. Da Studid auch andere Hochschulen zulässt, prüft die Anwendung den Identity Provider, sodass sich nur Angehörige der HWR Berlin anmelden können. Flask kannte ich vorher nicht und habe mich anhand der Vorlesungsunterlagen, der Flask-Dokumentation und ChatGPT eingearbeitet.

Weil wir Nutzer ihren Lernsessions und Teilnahmen zuordnen müssen, habe ich ein eigenes Benutzermodell sowie die Routen für Registrierung und Bearbeitung des Anzeigenamens erstellt.

**Nachweise:** [Studid API](https://github.com/JCM444/WebApp/commit/c6e643f), [Login-Routen](https://github.com/JCM444/WebApp/commit/2e050d3), [Callback und Logout](https://github.com/JCM444/WebApp/commit/1f2df48), [Beschränkung auf die HWR](https://github.com/JCM444/WebApp/commit/b2f2e18), [Benutzermodell](https://github.com/JCM444/WebApp/commit/20f2e9a), [Registrierung](https://github.com/JCM444/WebApp/commit/bf3e166), [Anzeigename](https://github.com/JCM444/WebApp/commit/e03fb81)

## 22.–23.11.2026 – Authentifizierungslogik, Formularverarbeitung und SQLAlchemy

Ich habe das zusätzlich gespeicherte Authentifizierungs-Flag entfernt, da sich der Login-Zustand über die User-ID bestimmen lässt, und die Prüfung zentral umgesetzt, damit nicht jedes Feature sie neu implementieren muss. `current_user()` und `login_user()` bündeln wiederkehrende Logik; meinen Teammitgliedern habe ich erklärt, wie sie über `current_user()` auf den angemeldeten Nutzer zugreifen.

Mein zunächst erstelltes Jinja-Makro für Formularfelder habe ich nach der Einarbeitung in WTForms und Bootstrap-Flask wieder entfernt, da die Frameworks diese Funktionalität bieten. Am 23.11. habe ich außerdem die Abfrage im Login-Callback von `User.query` auf `db.select()` umgestellt, damit die gesamte Anwendung denselben Abfragestil nutzt.

**Nachweise:** [User-ID als Login-Marker](https://github.com/JCM444/WebApp/commit/5573400), [Existenzprüfung des Nutzers](https://github.com/JCM444/WebApp/commit/a0dcf25), [current_user()](https://github.com/JCM444/WebApp/commit/6783beb), [login_user()](https://github.com/JCM444/WebApp/commit/aa43057), [Makro](https://github.com/JCM444/WebApp/commit/3db4e0f), [Umstellung auf WTForms](https://github.com/JCM444/WebApp/commit/a293d25), [db.select()](https://github.com/JCM444/WebApp/commit/6fcc2eb)

## 26.11.2026 – CSRF-Schutz

Nachdem wir das Thema in der Vorlesung behandelt hatten, habe ich den CSRF-Schutz global aktiviert, damit er nicht für jedes Feature separat implementiert werden muss.

**Nachweise:** [Globaler CSRF-Schutz](https://github.com/JCM444/WebApp/commit/b1e36d6)

## 07.12.2026 – Demo-Login und Fehlerbehandlung

Da die Anwendung auch ohne HWR-Account testbar sein muss, habe ich entsprechend den Projektanforderungen einen Demo-Login mit den Benutzern Johannes und Sarah implementiert, die den Personas unserer Value Proposition entsprechen. Das erleichtert dem Dozenten das Testen und hat unsere Entwicklung vereinfacht, da wir uns nicht bei jedem Test über Studid anmelden müssen.

Die Demo-Benutzer werden beim Start automatisch angelegt, sofern sie noch nicht existieren. Die Demo-Anmeldung nutzt dieselbe Funktion `login_user()` wie die reguläre Anmeldung, unbekannte Benutzer werden mit 404 abgewiesen. Zusätzlich habe ich die Fehlerbehandlung bei der Studid-API erweitert.

**Nachweise:** [Demo-Login](https://github.com/JCM444/WebApp/commit/a7a8ad2), [Fehlerbehandlung](https://github.com/JCM444/WebApp/commit/de952f8)

## 10.–11.12.2026 – Integration der HWR-Moduldaten

Während Helen die Funktion zum Erstellen von Lernsessions implementierte, stießen wir auf das Problem fehlender Moduldaten. Da mein Feature weitgehend fertig war, habe ich mich um deren Beschaffung gekümmert.

Nach Rücksprache mit dem Team haben wir uns für ein separates Python-Skript entschieden (Alternativen siehe DD-03), das die Moduldaten aus dem öffentlichen Vorlesungsverzeichnis der HWR ausliest und eine SQL-Datei für den Import erzeugt. Es ist bewusst von der Anwendung getrennt, da es nur der Datenbeschaffung dient. Für die Erstellung habe ich Codex verwendet. Die Agentic AI-Nutzung haben wir vorher mit dem Dozenten abgesprochen.

**Nachweise:** [Skript zur Modulbeschaffung](https://github.com/JCM444/WebApp/commit/3132951), [DD-03](../../design-decisions/dd-03.md)

## 14.12.2026 – Definition und Abstimmung der Product Rules

Ich habe gemeinsame Geschäftsregeln definiert, die für alle Features gelten, unter anderem dass der Organisator automatisch einen Platz belegt und zur maximalen Teilnehmerzahl zählt. Die Regeln zur Session-Erstellung (Termin in der Zukunft, mindestens zwei Personen), Kapazitätsgrenze und Absage (nur durch den Organisator, nur vor Beginn) habe ich mit dem Team abgestimmt.

Anschließend habe ich die bestehende Implementierung abgeglichen und noch fehlende Validierungen identifiziert. Die Umsetzung lag bei den Feature-Verantwortlichen.

**Nachweise:** [Product Rules](../../02-product-rules.md), [Commit](https://github.com/JCM444/WebApp/commit/e4b615b)

## 11.–14.12.2026 – Featureübergreifende UI-Verbesserungen und Abgabevorbereitung

Am 11.12. habe ich den aktuell ausgewählten Navigationspunkt fett und farbig hinterlegt hervorgehoben. Am 14.12. habe ich die Startseite, die bisher nur aus dem Einführungsbereich bestand, um den Bereich „Demnächst" mit den drei nächsten Lernsessions ergänzt. Dafür habe ich `get_all_sessions()`, `count_participants()` und das Jinja-Makro `session_row` wiederverwendet. Außerdem habe ich eine Styling-Inkonsistenz behoben: Die zentrale `.btn`-Regel überschrieb die Größen von `btn-sm`.

Zur Vorbereitung der Submission habe ich das Root-README überarbeitet (Installation, Demo-Zugänge, Teamübersicht), die Dokumentationsstruktur geprüft und mit dem Bewertungsraster des Dozenten abgeglichen.

**Nachweise:** [Aktiver Navigationspunkt](https://github.com/JCM444/WebApp/commit/18821df), [Startseite](https://github.com/JCM444/WebApp/commit/cdf5dca), [Button-Größen](https://github.com/JCM444/WebApp/commit/5ffd7b6), [Root-README](https://github.com/JCM444/WebApp/commit/021fd74)
