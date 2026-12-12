---
id: 1507
type: test_case
title: Fuhrpark-Übersicht mit Namen nur für berechtigte Rollen
preconditions: Von 38 Fahrzeugen sind 20 gebucht, 5 reserviert, 1 gesperrt und 12 frei.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin; Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; eine neue Buchung um 7:05 Uhr.
expected_result: Die Disponentin sieht 38 Fahrzeuge mit Zustand, bei „N-TE 107“ die buchende Person und 17:00 Uhr. Die neue Buchung erscheint in höchstens 10 Sekunden. Die Fahrerin sieht die Zustände, aber keine Namen.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1340]
  verifies: [1420, 1421, 1422, 1423]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/73
---
1. Die Disponentin öffnet die Übersicht.
2. Die Disponentin öffnet „N-TE 107“.
3. Ein zweites Testkonto bucht „N-TE 103“; die Disponentin misst die Zeit bis zur Anzeige.
4. Die Fahrerin öffnet „N-TE 107“.
