[← Contributors](README.md)

# Johannes Müller

## Meta-Goals

### Target grade

1,0

### Personal goals

- Ich möchte meine Python-Kenntnisse verbessern und Flask kennenlernen.
- Ich möchte besser verstehen, wie Frontend, Backend und Datenbank zusammenarbeiten.

[Meine ursprünglichen Lernziele und meine Zielnote vom 03.11.2026](https://github.com/JCM444/WebApp/commit/7cc69aa)

---

## Eidesstattliche Erklärung

**Johannes Müller, Matrikelnr.: 77209599657**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert.

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten – einschließlich KI-generierte Inhalte – ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

### Session-Teilnahme

Wenn Studierende unter „Entdecken“ eine passende Lerngruppe finden, können sie sich direkt einen Platz sichern. Ich habe den Beitritt, die Übersicht „Meine Teilnahmen“ und die Absage der eigenen Teilnahme umgesetzt. Wer vor Beginn absagt, gibt nur den eigenen Platz frei. Die Session bleibt für die anderen bestehen.

In der Tabelle `participation` werden Nutzer und Lernsessions verknüpft. `user_id` und `study_session_id` bilden zusammen den Primärschlüssel, sodass dieselbe Person einer Session nur einmal beitreten kann. Der Organisator belegt automatisch einen Platz (über `organizer_id`).

### Feature-Walkthrough

Die lokal gestartete App hat zwei Demozugänge (Sarah und Johannes). Sarah legt eine Session mit maximal 2 Plätzen an. Johannes nimmt den letzten freien Platz und gibt ihn danach wieder frei.

1. **Als Sarah anmelden.** Startseite → „Anmelden“ → unter „Demozugänge“ bei Sarah „Einloggen“.
2. **Session anlegen.** „Organisieren“ → Modul „Statistik“ wählen → Titel „Statistik zu zweit“, Beschreibung „Wir üben gemeinsam Hypothesentests.“, Termin morgen 14 Uhr, Ort „Raum 101“, Format „Vor Ort“, maximale Teilnehmerzahl **2** → Speichern.
3. **Platz prüfen.** Unter „Von mir organisiert“ den Titel öffnen. Es steht „Von dir organisiert“ und „1 Platz frei“. Kein Beitritts-Button für Sarah.
4. **Als Johannes beitreten.** Über das Profilsymbol oben rechts „Abmelden“ wählen → als Johannes einloggen → „Entdecken“ → „Statistik zu zweit“ öffnen → „Jetzt beitreten“. Zurück in „Entdecken“ steht „✓ Platz bestätigt“.
5. **Teilnahme prüfen.** „Meine Sessions“ → „Meine Teilnahmen“ → Titel öffnen. Beide Plätze belegt (Sarah unter „Organisiert von“, Johannes unter „Dabei sind“).
6. **Platz freigeben.** Über „Zurück zu meinen Teilnahmen“ zur Übersicht wechseln und bei „Statistik zu zweit“ auf „Teilnahme absagen“ klicken. Der Termin verschwindet aus „Meine Teilnahmen“. Unter „Entdecken“ ist wieder ein Platz frei.

**API prüfen.** Nach Schritt 5 einen zweiten Tab mit `http://127.0.0.1:5000/api/me/sessions` öffnen. Eintrag „Statistik zu zweit“ hat `"role": "participant"` und `"cancelled": false`. Nach Schritt 6 neu laden → Eintrag weg. Ohne Anmeldung (privates Fenster) kommt HTTP 401 mit `{"error":"Anmeldung erforderlich."}`.

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| **29.11.** Tabelle `participation` mit zusammengesetztem Primärschlüssel angelegt und in die DB-Initialisierung eingebunden. | [dee5e6a](https://github.com/JCM444/WebApp/commit/dee5e6a) · [Datenbankmodell](../../features/participation/models.py) | [Datenmodell](../03-data-model.md) |
| **03.–05.12.** Blueprint registriert, „Meine Sessions“ im Menü verlinkt. Aufruf mit und ohne Anmeldung geprüft. | [4250ea6](https://github.com/JCM444/WebApp/commit/4250ea6) · [342d3c9](https://github.com/JCM444/WebApp/commit/342d3c9) | [Anmeldeprüfung](../../features/identity/auth.py) |
| **12.12.** Beitritt und Absage umgesetzt. Route prüft Termin, Absagestatus, Belegung und bestehende Teilnahme. „Meine Teilnahmen“ zeigt die Sessions des angemeldeten Nutzers. | [897d1b8](https://github.com/JCM444/WebApp/commit/897d1b8) | [Product Rules](../02-product-rules.md) |
| **12.–14.12.** Detailansicht aus den Listen erreichbar gemacht. Nur Organisator und Teilnehmende sehen die Namen. Abgesagte/vergangene Sessions zeigen Status. | [df790d3](https://github.com/JCM444/WebApp/commit/df790d3) · [0fe1d95](https://github.com/JCM444/WebApp/commit/0fe1d95) | [Product Rules](../02-product-rules.md) |
| **14.12.** Beitritt zur eigenen Session ausgeschlossen. Platzberechnung in Übersicht, Detail und Beitrittsprüfung angeglichen (Organisator zählt als ein Platz). | [b4ac186](https://github.com/JCM444/WebApp/commit/b4ac186) · [520329c](https://github.com/JCM444/WebApp/commit/520329c) | [Product Rules](../02-product-rules.md) |
| **15.12.** Gemeinsamer Endpunkt `GET /api/me/sessions` für persönliche Termine. Zentrale Anmeldeprüfung um JSON-Fehlerantwort ergänzt. | [24ccb93](https://github.com/JCM444/WebApp/commit/24ccb93) | [DD-07](../design-decisions/dd-07.md) |

---

## Portfolio Ownership

In unserem Viererteam habe ich **Portfolio C** übernommen (Nutzerführung + Abstimmung von Design und Code). Zusätzlich habe ich nach Absprache die REST-API übernommen.

| Portfolio Task | Proof |
| :-- | :-- |
| **User Experience** | |
| Maintain the central user journey | **23.11.–13.12.** In [DD-02](../design-decisions/dd-02.md) Wege vom Finden zum Beitreten und zur Absage beschrieben. Wechsel zu „Organisieren“ jederzeit möglich. [a3eb273](https://github.com/JCM444/WebApp/commit/a3eb273) · [9dbdd33](https://github.com/JCM444/WebApp/commit/9dbdd33) |
| Integrate navigation and page structure | **03.–14.12.** „Meine Sessions“ verlinkt. Rücknavigation der Detailseite abhängig von der Herkunft. Menü bleibt korrekt hervorgehoben. [4250ea6](https://github.com/JCM444/WebApp/commit/4250ea6) · [68bac51](https://github.com/JCM444/WebApp/commit/68bac51) |
| Integrate forms and feedback | **12.12.** Nach Beitritt „✓ Platz bestätigt“. Fehler unter „Entdecken“. Leere Liste unter „Meine Teilnahmen“ erklärt. [897d1b8](https://github.com/JCM444/WebApp/commit/897d1b8) |
| Maintain UI terminology | **12.–14.12.** „Teilnahme absagen“ (eigener Platz) vs. „Session absagen“ (ganze Gruppe) klar getrennt. [897d1b8](https://github.com/JCM444/WebApp/commit/897d1b8) |
| **Design + Code Coherence** | |
| Enforce software-design boundaries | **29.11.–12.12.** Tabelle, Beitritt und Absage im Feature `participation`. Detailseite in `discovery` nutzt dieselbe Route. [dee5e6a](https://github.com/JCM444/WebApp/commit/dee5e6a) · [df790d3](https://github.com/JCM444/WebApp/commit/df790d3) |
| Integrate cross-cutting code conventions | **12.–15.12.** Makro `session_row` um verlinkte Titel erweitert. Gleiche CSS-Variable für freie Plätze. API nutzt zentrale Anmeldung. [df790d3](https://github.com/JCM444/WebApp/commit/df790d3) · [5773bb4](https://github.com/JCM444/WebApp/commit/5773bb4) · [24ccb93](https://github.com/JCM444/WebApp/commit/24ccb93) |
| Monitor code integration | **03.12.** Zugriff auf „Meine Sessions“ mit/ohne Anmeldung geprüft. [342d3c9](https://github.com/JCM444/WebApp/commit/342d3c9) · **14.12.** Platzzählung in drei Funktionen angeglichen. [520329c](https://github.com/JCM444/WebApp/commit/520329c) |
| **API – zusätzliche Aufgabe im Team** | |
| Define the API purpose | **07.–15.12.** Gemeinsame Liste vs. zwei getrennte Listen für Kalenderansicht verglichen ([DD-07](../design-decisions/dd-07.md)). |
| Integrate API behavior | **15.12.** `GET /api/me/sessions` sortiert nach Datum (bei gleicher Zeit nach ID). `role` und `cancelled` gesetzt. [24ccb93](https://github.com/JCM444/WebApp/commit/24ccb93) |
| Verify API readiness | **15.12.** Mit Demozugang Johannes Reihenfolge und Rolle geprüft. Ohne Anmeldung HTTP 401. [DD-07 – Implementierung und Überprüfung](../design-decisions/dd-07.md#implementierung-und-überprüfung) |

---

## Design Decisions that I led

- [02: Wie strukturieren wir die Navigation zwischen dem Finden, Organisieren und Verwalten von Lernsessions?](../design-decisions/dd-02.md)
- [07: Ein oder zwei REST-Endpunkte für „Meine Sessions“?](../design-decisions/dd-07.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | Entwicklungsumgebung und Git | Projektstruktur und Einrichtung | Einrichtung von VS Code, Python, Flask und gemeinsame Arbeit im Repo geklärt. |
| 02 | ChatGPT | Projektidee und Aufgabenverteilung | Value Proposition und Feature C | Rückmeldungen zur Idee und zur Aufgabenverteilung im Team besprochen. |
| 03 | ChatGPT | Datenmodell | `participation/models.py`, `db.py` | Zusammengesetzten Primärschlüssel für die Verknüpfung Nutzer ↔ Session nachvollzogen und selbst umgesetzt. |
| 04 | ChatGPT | „Meine Sessions“ | `app.py`, `participation/routes.py`, Templates, `base.html` | Zusammenspiel von Route, Template und Navigation besprochen, dann selbst eingebunden und getestet. |
| 05 | ChatGPT | Vergleich der API-Varianten | DD-07 und Beispieldaten | Gemeinsamen vs. getrennte Endpunkte verglichen. Drei JSON-Beispiele angelegt und mit Python ausgewertet. |
| 06 | ChatGPT | REST-API | `participation/routes.py`, `identity/auth.py` | Aufbau von `GET /api/me/sessions` und Anmeldeprüfung geklärt, dann selbst umgesetzt und geprüft. |
| 07 | ChatGPT | Beitritt, Absage und Platzberechnung | `participation/routes.py`, `discovery/` | Speichern/Löschen einer Teilnahme und Rolle des Organisators besprochen. Zählung selbst angepasst und getestet. |
| 08 | ChatGPT | Detailansicht | `discovery/routes.py`, `session_detail.html` | Ursachen für 404, Verlinkung aus den Listen und Darstellung der Sessionzustände besprochen. |
| 09 | Qwen Coder 1.5B (LM Studio) | Autovervollständigung in VS Code | Modell, Routen und Template der Teilnahme | Kurze Zeilen und wiederkehrende Muster vorgeschlagen. Nur bei Bedarf geprüft, angepasst und übernommen. |