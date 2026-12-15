[← Contributors](README.md)


# Jakob Mehl

## Meta-Goals

### Target grade

1.0

### Personal goals

- Allgemeinverständnis im Programmieren erhöhen und Fähigkeiten verbessern
- Git vollständig beherrschen
- Systematisches Arbeiten beim Programmieren können

---

## Eidesstattliche Erklärung

**[Jakob Mehl, Matrikelnr.: 77205774211]**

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

### Feature A: Discovery (Lernsessions entdecken)

In diesem Projekt bin ich verantwortich für den bereich "Entdecken". Dort finden Studenten alle anstehenden, nicht abgesagten Lernsessions, nach Datum sortiert und gruppiert. Im Suchfeld kann nach Titel oder Modul gesucht werden und mit einer Seitenleiste nach Modul und Zeitraum gefiltert werden. Außerdem habe ich ein Jinja-Macro ('Session_row') gebaut, mitdem sich Lernsessions einheitlich auf allen Seiten darstellen lassen. (Startseite, „Entdecken“, „Meine Teilnahmen“, „Von mir organisiert)

### Walkthrough

**Voraussetzung:** App ist Lokal gestartet auf der Loginseite als  Demo-Nutzer **Joahnnes** angemeldet.

1. **Entdecken öffnen:** Oben, in der Navigation auf "Entdecken" klicken. Dort erscheinen alle anstehenden, nicht abgesagten Sessions nach Datum sortiert. Über jeder Gruppe steht das Datum auf Deutsch (z.B. Montag, 14. Dezember), Uhrzeit, Titel, Modul, Ort und freie Plätze mit Platzanzeige.
2. **Suchen:** Im Suchfeld z.B. nach "Statistik" suchen. Eine Liste erscheint die nur die Sessions anzeigt, die den Suchbegriff im Titel oder Modulnamen stehen haben. 
3. **Nach Modul filtern:** Links, in der Seitenleiste unter "Modul" ein Modul anklicken. Die Zahl neben dem Modul zeigt an, wie viele Sessions es davon gibt.
4. **Nach Zeitraum filtern:** In der selben Seitenleiste unter "Zeitraum" auf "Nächste 7 Tage" klicken. Es bleiben nur noch Sessions die in de nächsetn 7 Tagen statt finden.
5. **Leeres Ergebnis:** Nach einem Begriff suchen, zudem es keine Session gibt (z.B. zyx). Es erscheint "Keine Sessions zu deiner Suche gefunden" und der Link "Filter zurücksetzen" der die Filter zurücksetzt.
6. **Einheitliche Darstellung (Macro):** Startseite, „Meine Sessions-> Meine Teilnahmen“ und „Meine Sessions-> Von mir organisiert“ öffnen. Sessions sehen überall gleich aus, weil alle Seiten das Macro `session_row` benutzen.

**Proof:**

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Discovery-Feature (als Blueprint) mit Route und Template angelegt | [af3fffc](https://github.com/JCM444/WebApp/commit/af3fffc) | [Flask Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/) |
| Session-Discovery in `services.py` mit fake Sessions umgesetzt | [e3b21ed](https://github.com/JCM444/WebApp/commit/e3b21ed) | Vorlesungsunterlagen |
| Sessions aus der Datenbank laden statt fake Sessions | [b50007a](https://github.com/JCM444/WebApp/commit/b50007a) | [FSWD: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask-SQLAlchemy Queries](https://flask-sqlalchemy.palletsprojects.com/en/stable/queries/) |
| Wiederverwendbares Macro `session_row` für die Session-Ansicht | [a9c7c7f](https://github.com/JCM444/WebApp/commit/a9c7c7f), [38e2abb](https://github.com/JCM444/WebApp/commit/38e2abb), [07db4b1](https://github.com/JCM444/WebApp/commit/07db4b1) | [Jinja: Macros & Call](https://jinja.palletsprojects.com/en/stable/templates/#macros) |
| Deutsches Datum Filter `german_date` und CSS für die Session-Liste | [45969cc](https://github.com/JCM444/WebApp/commit/45969cc) | [Flask: Registering Filters](https://flask.palletsprojects.com/en/stable/templating/#registering-filters) |
| Suche und Filter (Modul, Zeitraum) in `get_all_sessions` | [535b7f7](https://github.com/JCM444/WebApp/commit/535b7f7) | [FSWD: SQLAlchemy](https://hwrberlin.github.io/fswd/sqlalchemy.html), [Flask: Request-Daten](https://flask.palletsprojects.com/en/stable/quickstart/#accessing-request-data) |
| Suchfeld und Filter-Seitenleiste in der Oberfläche | [7ee38b8](https://github.com/JCM444/WebApp/commit/7ee38b8) | [Bootstrap Grid](https://getbootstrap.com/docs/5.3/layout/grid/) |
| Design Decision zur Suche | [DD-05](../../design-decisions/dd-05.md), [47a6ce5](https://github.com/JCM444/WebApp/commit/47a6ce5) | [FSWD: Design Decisions](https://hwrberlin.github.io/fswd/design-decisions.html) |
| Design Decision zum Session-Macro | [DD-06](../../design-decisions/dd-06.md), [84a0bbb](https://github.com/JCM444/WebApp/commit/84a0bbb) | [Jinja Template Designer Documentation](https://jinja.palletsprojects.com/en/stable/templates/) |

---

## Portfolio Ownership

Ich habe **Portfolio A** in unserer **4er Gruppe** übernommen.


| Portfolio Task | Proof |
| :-- | :-- |
| **Discovery Process** | |
| Plan discovery activities | Mit der Gruppe in Person und auf Whatsapp besprochen |
| Maintain discovery evidence | [Umfrage Nachhilfe (CSV)](../../assets/csv/Umfrage%20Nachhilfe.csv), [ad0c555](https://github.com/JCM444/WebApp/commit/ad0c555) |
| | Happy Paths: [HappyPath](../../assets/images/HappyPath.jpeg), [DS_HappyPath](../../assets/images/DS_HappyPath.jpeg), [SS_HappyPath](../../assets/images/SS_HappyPath.jpeg), [48248be](https://github.com/JCM444/WebApp/commit/48248be) |
| Identify discovery gaps | [ad0c555](https://github.com/JCM444/WebApp/commit/ad0c555) |
| **API** | Übernommen von **Johannes** nach Absprache mit dem Team |
| Define the API purpose | -||- |
| Integrate API behavior | -||- |
| Verify API readiness | -||- |

### Weitere Beiträge
- Value Proposition überarbeitet ([Value Proposition](../../01-value-proposition.md), [48248be](https://github.com/JCM444/WebApp/commit/48248be), [ad0c555](https://github.com/JCM444/WebApp/commit/ad0c555))
- Dokumentationsstruktur bei `docs/assets` aufgeräumt ([ad0c555](https://github.com/JCM444/WebApp/commit/ad0c555))
- Die Discovery Ergebnisse umgesetzt. Die Suche ist mit Umfragewerten und der Persona Johannes begründet ([DD-05](../../design-decisions/dd-05.md))
- Gemeinsames Macro 'session_row' erstellt ([a9c7c7f](https://github.com/JCM444/WebApp/commit/a9c7c7f), [38e2abb](https://github.com/JCM444/WebApp/commit/38e2abb), [07db4b1](https://github.com/JCM444/WebApp/commit/07db4b1))

---

## Design Decisions that I led

- [05: Wie setzen wir die Suche nach Lernsessions um?](../../design-decisions/dd-05.md)
- [06: Wie stellen wir Lernsessions auf mehreren Seiten einheitlich dar?](../../design-decisions/dd-06.md)
---

## AI Directory



| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 01  | ChatGPT | Erklärhilfe: Jinja-Macros nachvollziehen (`{% macro %}`, `{% call %}` / `caller()`, Parameter) | `templates/macros/sessions.html` (`session_row`), [DD-06](../../design-decisions/dd-06.md) | Fragen zum Verständnis, wenn Jinja Quelle nicht gereicht hat |
| 02  | ChatGPT | Erklärhilfe: SQLAlchemy Abfragen für Suche und Filter (`join`, `ilike`, `or_`) | `features/discovery/services.py` (`get_all_sessions`), [DD-05](../../design-decisions/dd-05.md) | Vertiefung der Vorlesungsinhalte zu SQLAlchemy |
| 03  | ChatGPT | Erklärhilfe: Flask-Blueprints, Routen und URL-Parameter (`request.args` & GET-Formulare) | `features/discovery/routes.py`, `discovery.html` (Suchfeld, Filter-Links) | Vertiefung der Vorlesungsinhalte zu Flask |
| 04  | ChatGPT | Bugfix: Auf der Seite „Entdecken“ war der Session-Name in der Liste eingerückt | `static/css/style.css` (`.session-row.has-actions`, `.session-actions .btn`), [84a0bbb](https://github.com/JCM444/WebApp/commit/84a0bbb) | Fehler beschrieben und nach Lösungsansatz gefragt. Umgesetzt-> Spaltenbreite im Grid um einige Pixel vergrößert und `white-space: nowrap` für die Buttons ergänzt |
