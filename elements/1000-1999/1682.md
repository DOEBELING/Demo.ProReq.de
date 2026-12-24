---
id: 1682
type: architecture_decision
title: Betrieb im Rechenzentrum des Kurierdienstes statt in einer Cloud
status: approved
links:
  addresses: [1610, 1615, 1632]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/35
---
## Context

Das Backend braucht einen Ort zum Betrieb. Der Kurierdienst betreibt in Nürnberg ein kleines Rechenzentrum mit einer Container-Plattform für seine Tourenplanung. Die IT hat mit Felix Rademacher (PE#1111) eine Person für den Betrieb.

## Decision Drivers

- Personendaten liegen im Rechenzentrum des Kurierdienstes in Nürnberg (RQ#1610).
- Gebaut und ausgeliefert wird nur über die Pipeline des Kunden (RQ#1615).
- Das Backend ist von 5 bis 22 Uhr zu 99,5 % verfügbar (RQ#1632).

## Options

- **A:** die Container-Plattform im Rechenzentrum des Kurierdienstes.
- **B:** eine Cloud mit Rechenzentrum in der EU, betrieben von der Agentur.
- **C:** ein gemieteter Server bei einem Hoster in Deutschland.

## Decision

A. Nur A erfüllt die Vorgabe zum Speicherort ohne Ausnahme. Die Pipeline des Kunden liefert schon heute auf diese Plattform aus.

B wäre nach der Vorgabe nicht erlaubt. Die Geschäftsführung wollte die Vorgabe für die Fuhrpark-App auch nicht ändern. C verliert, weil die IT einen zweiten Ort für Sicherung und Überwachung einrichten müsste.

## Consequences

- Gut: Sicherung, Überwachung und Updates laufen wie für die anderen Systeme des Kurierdienstes.
- Gut: Kein weiterer Vertrag zur Auftragsverarbeitung für den Betrieb.
- Schlecht: Die Verfügbarkeit hängt am einzigen Rechenzentrum; es gibt keinen zweiten Standort. Die eigene Buchung ohne Netz (RQ#1633) und das Schlüsselbrett überbrücken einen Ausfall am Morgen.
