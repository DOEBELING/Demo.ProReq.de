---
id: 1683
type: architecture_decision
title: Pseudonyme Auswertung der Tempoverstöße
status: approved
links:
  addresses: [1611, 1612, 1644]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/52
---
## Context

In v2 zählt die Fuhrpark-App die Tempoverstöße je Monat. Die Geschäftsführung wollte eine öffentliche Rangliste „Bleifuß des Monats“. Betriebsrat und Datenschutz haben widersprochen. Die Einigung vom 9. April 2026 erlaubt die namentliche Sicht nur der Fuhrparkleitung (EV#1028).

## Decision Drivers

- Die Auswertung folgt der Betriebsvereinbarung (RQ#1612).
- Buchungsdaten dienen nur festgelegten Zwecken (RQ#1611).
- Fremde Verstöße bleiben Fahrerinnen und Fahrern verborgen (RQ#1644).

## Options

- **A:** Der Auswertungsdienst rechnet mit Namen; die Rechte der Rollen filtern die Anzeige.
- **B:** Der Auswertungsdienst rechnet nur mit Pseudonymen. Einen Namen löst nur der Buchungsdienst auf, und nur für die Fuhrparkleitung.
- **C:** Der Auswertungsdienst rechnet nur anonyme Summen und kennt keine einzelnen Personen.

## Decision

B. Ein Fehler in den Rechten kann so keine Namen zeigen, weil der Auswertungsdienst keine kennt. Die Fuhrparkleitung sieht trotzdem, mit wem sie sprechen muss.

A verliert, weil ein einziger Fehler in den Rechten alle Namen offenlegt. C verliert, weil die Fuhrparkleitung nach der Betriebsvereinbarung namentlich auswerten darf. Auch den „Schutzengel des Monats“ mit Opt-in könnte C nicht zeigen.

## Consequences

- Gut: Der Betriebsrat kann prüfen, dass nur ein Baustein Namen auflöst (ARC5#1652).
- Gut: Die Datenschutz-Folgenabschätzung bewertet das Risiko der Auswertung als gering.
- Schlecht: In kleinen Gruppen lassen sich Pseudonyme erraten (CO#1703).
