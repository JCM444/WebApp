# Study Circle

Study Circle ist eine Webanwendung für Studierende der HWR Berlin,
die gemeinsam lernen und sich auf Prüfungen vorbereiten möchten.
Studierende können modulbezogene Lernsessions organisieren,
finden und ihnen direkt beitreten.

![](docs/assets/images/real-screenshot-startseite.png)

## Funktionen

- Anmeldung über den Hochschulaccount mittels Studid
- Suche und Filterung von Lernsessions
- Erstellung und Organisation eigener Lernsessions
- Beitritt zu Lernsessions und Verwaltung eigener Teilnahmen

## Setup

### 1. Repository klonen

```bash
git clone https://github.com/JCM444/WebApp.git
cd WebApp
```

### 2. Virtuelle Umgebung erstellen

```bash
python -m venv .venv
```

Aktivierung unter Windows:

```bash
.venv\Scripts\activate
```

Aktivierung unter macOS und Linux:

```bash
source .venv/bin/activate
```

### 3. Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

### 4. Anwendung starten

```bash
flask run
```

Die Anwendung ist anschließend unter
http://127.0.0.1:5000 erreichbar.

Die SQLite-Datenbank befindet sich unter `instance/app.db`.
Die Datenbanktabellen und Demo-Nutzer werden bei Bedarf
beim Start der Anwendung angelegt.

## Demo-Zugang

Zum Testen der Anwendung stehen auf der Login-Seite zwei
Demo-Nutzer zur Verfügung:

- Sarah
- Johannes

Dadurch kann die Anwendung auch ohne Hochschulaccount
getestet werden.

## API

`GET /api/me/sessions` liefert alle Lernsessions des angemeldeten
Nutzers (organisiert und beigetreten), nach Datum sortiert.
Die Anmeldung erfolgt über das Session-Cookie: erst im Browser
einloggen, dann den Endpunkt im selben Browser aufrufen.

```json
[
  {
    "id": 2,
    "title": "SQL-Klausurvorbereitung",
    "date": "2027-01-14T14:00:00",
    "location": "HWR Bibliothek, Tisch 4",
    "role": "organizer",
    "cancelled": false
  }
]
```

- `role`: `organizer` oder `participant`
- Ohne Anmeldung: `401` mit `{"error": "Anmeldung erforderlich."}`

Begründung: [Design Decision 07](docs/design-decisions/dd-07.md)

## Dokumentation

- [Value Proposition](docs/01-value-proposition.md)
- [Product Rules](docs/02-product-rules.md)
- [Data Model](docs/03-data-model.md)
- [Design Decisions](docs/design-decisions/README.md)

## Team und Verantwortlichkeiten

Jedes Teammitglied verantwortet ein Vertical Feature, das
die Benutzeroberfläche, Anwendungslogik und Datenintegration
der jeweiligen Funktion umfasst.

Zusätzlich übernimmt jedes Teammitglied ein Portfolio mit
featureübergreifenden Aufgaben.

| Name | Vertical Feature | Portfolio |
|---|---|---|
| Jakob Mehl | A – Discovery | A – Discovery Process, |
| Helen Wolf | B – Organization | B – App Scope, Data Integration |
| Johannes Müller | C – Participation | C – User Experience, Design & Code Coherence, API |
| Ahmed Bauer | D – Identity | D – Product Rules, Documentation Quality, Repository Delivery |

Die individuellen Beiträge, Lernziele und Arbeitstagebücher
befinden sich unter [Contributions](docs/contributions/).
