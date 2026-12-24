---
type: context_page
title: Versionen und Releases
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
# Versionen und Releases

Das Projekt kennt zwei Versionen und eine Erkundung. Welche Anforderung zu welcher Version gehört, sagt ihr Feld „Version“. Petra Wendel stimmt den geplanten Inhalt jeder Version ab; Heiko Bleifuß gibt jedes Release frei.

## Version v1: Buchen und Strafzettel

- **Inhalt:** Fahrzeuge buchen, reservieren und zurückgeben, die Übersicht des Fuhrparks, Strafzettel hochladen, den Fahrer zur Tatzeit ermitteln und ihn der Bußgeldstelle benennen.
- **Termin:** live seit dem 5. Oktober 2026 (EV#1014).
- **Kriterien für das Release:** Alle Flows der Version sind umgesetzt und getestet, der Beta-Test mit zehn Fahrern ist abgeschlossen (EV#1013), und die Betriebsvereinbarung ist unterschrieben (EV#1012).

## Version v2: Monatsauswertung

- **Inhalt:** die Auswertung der Tempoverstöße des Monats für die Fuhrparkleitung (UC#1327), die eigenen Verstöße für jede Fahrerin (UC#1328) und der „Schutzengel des Monats“. Dazu kommt die Reservierung für den nächsten Tag (CO#1062).
- **Termin:** geplant für April 2027 (EV#1017). Vorher gilt bis Jahresende der Änderungsstopp (EV#1016).
- **Kriterien für das Release:** Alle Flows der Version sind umgesetzt und getestet, die DSFA deckt die Auswertung ab, und der Betriebsrat hat die Ansichten vor dem Release gesehen.

## Erkundung: Rückkehr der Fahrzeuge schätzen

- **Inhalt:** Die Erkundung prüft die Hypothese, dass eine KI aus alten Buchungen schätzen kann, wann ein Fahrzeug wieder im Depot ist.
- **Termin:** offen. Die Entscheidung fällt 2027 (EV#2024); ob sie v2 betrifft, ist ein offener Punkt (CO#2023).
- **Stand:** Entwurf. Eine Erkundung ist keine Version; sie wird erst nach der Entscheidung Teil einer Version.

Releases im Code-Repository erscheinen von selbst im Kalender, etwa `fuhrpark-app/v1.0.0`. Sprints und Increments sind keine Versionen; sie bleiben auf dem Board.