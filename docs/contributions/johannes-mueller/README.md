# Mein Feature - Session-Teilnahme

Ich verantworte bei Study Circle die Teilnahme an Lernsessions.
Wer eine passende Gruppe gefunden hat, soll direkt einen Platz
reservieren können. Unter „Meine Sessions“ findet man den Termin
wieder und kann die Teilnahme absagen, falls etwas dazwischenkommt.
Der Platz ist dann für andere frei.

## Funktionsumfang

Mein Feature umfasst vier Punkte:

- Beitreten und wieder austreten
- Eigene Teilnahmen unter „Meine Sessions“ anzeigen und verwalten
- Teilnehmerliste einer Session einsehen
- Beim Beitritt prüfen, ob noch Plätze frei sind und ob man
  schon angemeldet ist

## Aktueller Stand am 05.12.2026

Die Tabelle `participation` im Datenmodell steht. Jede Zeile
verknüpft einen Nutzer mit einer Lernsession. Die beiden IDs
bilden gemeinsam den Primärschlüssel. So kann dieselbe Person
nicht doppelt für dieselbe Session eingetragen werden.

Die Seite „Meine Sessions“ habe ich angelegt und ins Menü
eingebunden. Sie nutzt das gemeinsame Layout und den
bestehenden Login-Schutz.

Unter „Meine Teilnahmen“ steht bisher ein Platzhalter.
Als Nächstes sollen die gespeicherten Teilnahmen des
angemeldeten Nutzers erscheinen.

Offen sind außerdem der Beitritt mit Platzprüfung, das
Absagen der eigenen Teilnahme und die Teilnehmerliste.

## So lässt sich der aktuelle Stand prüfen

**Voraussetzung:** Die App muss lokal laufen.

1. Bei Study Circle anmelden.
2. Im Menü auf „Meine Sessions“ klicken.
3. Die URL endet auf `/meine-sessions`. Auf der Seite stehen
   die Überschriften „Meine Sessions“ und „Meine Teilnahmen“.
4. Die URL in einem privaten Browserfenster ohne Anmeldung
   öffnen.
5. Die App leitet zur Anmeldeseite weiter.

Am 03.12.2026 habe ich beide Zustände im Browser geprüft:
Angemeldet ließ sich die Seite öffnen, ohne Anmeldung
erschien die Anmeldemaske.

## Meine Beiträge im Code

| Datum | Beitrag | Nachweis |
| --- | --- | --- |
| 29.11.2026 | Die Tabelle `participation` definiert und in die Datenbankinitialisierung eingebunden. | Commit `dee5e6a` |
| 03.12.2026 | Die Seite „Meine Sessions“ angelegt und in die Navigation eingebunden. | Commit `4250ea6` |

## Meine Design Decisions

### DD 02 - Navigation

Datei: `dd-02.md`

In DD 02 vergleiche ich drei direkte Menüpunkte mit einem
zentralen Dashboard. Die direkte Navigation habe ich für
„Meine Sessions“ umgesetzt.

Ein eigener Dashboard-Entwurf und der praktische Vergleich
beider Varianten stehen noch aus.

### Zweite Design Decision

Die zweite Design Decision ist noch offen

## Portfolio C - Nutzerführung und Code-Konsistenz

Neben meinem eigenen Feature koordiniere ich mit dem Team,
wie die einzelnen Bereiche der App zusammenarbeiten.

### Nutzerführung (User Experience)

Ich achte darauf, dass die Wege durch die App verständlich
sind und wir Begriffe, Formulare und Rückmeldungen einheitlich
verwenden.

Klar muss etwa sein, ob jemand die eigene Teilnahme oder
die ganze Session absagt.

