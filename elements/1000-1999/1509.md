---
id: 1509
type: test_case
title: Fahrzeug zurückgeben
preconditions: Die Fahrerin hat eine laufende Buchung von „N-TE 107“. Der letzte Kilometerstand ist 48.000.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Kilometerstände 47.999 und 48.213.
expected_result: Die App lehnt 47.999 ab und nimmt 48.213 an. „N-TE 107“ ist nach höchstens 10 Sekunden in der Übersicht frei.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1345]
  verifies: [1427, 1428, 1429]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/74
---
1. Die Fahrerin beendet die Buchung.
2. Die Fahrerin gibt 47.999 ein.
3. Die Fahrerin gibt 48.213 ein und bestätigt den Tankstand.
