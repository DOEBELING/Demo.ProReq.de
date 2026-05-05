---
id: 1680
type: architecture_decision
title: Kotlin Multiplatform statt zwei nativer Apps
status: approved
links:
  addresses: [1613, 1614, 1635, 1642]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/34
---
## Context

Die Fuhrpark-App läuft auf Firmen-Smartphones mit iOS und mit Android. Das Team hat zwei Entwicklerinnen für die App. Der Kurierdienst zahlt die Wartung beider Plattformen über Jahre.

## Decision Drivers

- Die App muss unter iOS ab Version 17 laufen (RQ#1613).
- Die App muss unter Android ab Version 12 laufen (RQ#1614).
- Die App muss barrierefrei nach WCAG 2.1 AA sein (RQ#1635).
- Eine neue Version eines Betriebssystems muss die App in 30 Tagen unterstützen (RQ#1642).
- Die Kosten der Wartung sollen niedrig bleiben.

## Options

- **A:** zwei native Apps, je eine für iOS und für Android.
- **B:** eine App mit Kotlin Multiplatform: gemeinsamer Code in Kotlin, die Oberfläche je Plattform mit deren eigenen Mitteln.
- **C:** eine Web-App im Browser des Smartphones.

## Decision

B. Eine Codebasis halbiert die Arbeit für Logik, Warteschlange und Schnittstelle. Weil die Oberfläche die Bausteine der Plattform nutzt, arbeiten die Screenreader beider Plattformen wie gewohnt. Das Backend ist ebenfalls in Kotlin geschrieben; das Team teilt die Datenmodelle mit ihm.

A verliert bei den Kosten: Jede Funktion wäre zweimal zu bauen und zu testen. C verliert bei der Buchung ohne Netz (RQ#1633): Eine Web-App hält die eigenen Buchungen nicht zuverlässig, wenn der Browser sie im Hintergrund beendet.

## Consequences

- Gut: Eine Funktion wird einmal gebaut und auf beiden Plattformen gleich getestet.
- Gut: Mira Haas (PE#1103) und Timo Brandl (PE#1104) arbeiten im selben Code.
- Schlecht: Die Oberfläche ist je Plattform zu bauen; das kostet mehr als eine gemeinsame Oberfläche.
- Schlecht: Die Barrierefreiheit ist je Plattform zu prüfen; unter Android fehlt noch ein Teil (RQ#1635).
