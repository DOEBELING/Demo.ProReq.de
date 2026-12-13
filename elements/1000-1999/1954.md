---
id: 1954
type: architecture_decision
title: Auswertung der Verstöße als eigener Dienst
status: specified
links:
  addresses: [1669, 1612]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/156
---
## Context

Die Monatsauswertung der Tempoverstöße (UC#1327) ist ab v2 vorgesehen. Sie darf Namen nur für die Fuhrparkleitung auflösen (RQ#1669), und die Betriebsvereinbarung begrenzt, was sie auswerten darf (RQ#1612).

## Decision Drivers

- Der Auswertungsdienst liest Verstöße nur mit Pseudonym (RQ#1669).
- Ein Fehler in der Auswertung darf Buchen und Rückgabe nicht stören (RQ#1632).

## Options

- **A:** Die Auswertung ist ein Modul des Buchungsdienstes.
- **B:** Die Auswertung ist ein eigener Dienst mit eigener Datenhaltung der Pseudonyme.

## Decision

B. Der Dienst hat nur Pseudonyme und keinen Zugriff auf Namen. Nur der Buchungsdienst löst einen Namen für die Fuhrparkleitung auf.

A verliert, weil jede Änderung an der Auswertung dann das Risiko trägt, Buchungen zu stören, und weil ein Fehler Namen und Pseudonyme zusammenführen könnte.

## Consequences

- Gut: Die Datenschutz-Folgenabschätzung prüft einen kleinen Dienst, nicht das ganze Backend.
- Schlecht: Ein Dienst mehr im Betrieb der IT; sein Betrieb steht im Betriebshandbuch.
