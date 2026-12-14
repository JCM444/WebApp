# Data Model

## Overview

StudyCircle speichert Benutzer, Lernsessions, HWR-Module und
Teilnahmen an Lernsessions in einer SQLite-Datenbank.
Der Zugriff auf die Datenbank erfolgt über SQLAlchemy.

Organisatoren und Teilnehmer werden nicht als unterschiedliche
Benutzertypen modelliert, da jeder Nutzer sowohl Lernsessions
organisieren als auch an anderen Lernsessions teilnehmen kann.

## Entity-Relationship Diagram

```mermaid
erDiagram
    direction TB

    User ||--o{ StudySession : organisiert
    Module ||--o{ StudySession : beinhaltet
    User ||--o{ Participation : nimmt_teil
    StudySession ||--o{ Participation : hat

    User {
        int id PK
        string auth_identifier UK
        string display_name
    }

    StudySession {
        int id PK
        string title
        string description
        datetime date
        int organizer_id FK
        string location
        string format
        int module_id FK
        int max_participants
        datetime cancelled_at
    }

    Module {
        int id PK
        string name
    }

    Participation {
        int user_id PK, FK
        int study_session_id PK, FK
    }
```

## Entities and Relationships

### User

Die Identität eines Nutzers wird durch den eindeutigen
`auth_identifier` abgebildet.

Ob ein Nutzer Organisator oder Teilnehmer ist, ergibt sich
aus seiner Beziehung zur jeweiligen Lernsession.

### StudySession

Jede Lernsession ist einem Organisator und einem Modul
zugeordnet.

Der Organisator belegt implizit einen Teilnehmerplatz und
benötigt daher keinen zusätzlichen Eintrag in der
Participation-Tabelle.

Abgesagte Lernsessions werden nicht gelöscht, sondern durch
das Attribut `cancelled_at` gekennzeichnet.

### Module

Die Module der HWR Berlin werden in einer eigenen Tabelle
gespeichert. Dadurch können mehrere Lernsessions demselben
Modul zugeordnet werden, ohne den Modulnamen redundant in
jeder Lernsession zu speichern.

### Participation

Die Participation-Tabelle bildet die n:m-Beziehung zwischen
Benutzern und Lernsessions ab.

Der zusammengesetzte Primärschlüssel aus `user_id` und
`study_session_id` verhindert doppelte Teilnahmen.

Die Anzahl der freien Plätze wird anhand der maximalen
Teilnehmerzahl, der bestehenden Teilnahmen und des
Organisators berechnet und nicht separat gespeichert.