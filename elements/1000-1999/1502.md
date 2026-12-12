---
id: 1502
type: test_case
title: Reservierung innerhalb von 30 Minuten übernehmen
preconditions: Für das Testkonto „fahrerin-01“ ist „N-TE 107“ ab 6:30 Uhr reserviert. Die Uhr der Testumgebung steht auf 6:45 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
expected_result: Die Reservierung steht über den freien Fahrzeugen. Nach der Übernahme ist sie eine laufende Buchung, und die App zeigt Haken 12.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1331]
  verifies: [1408, 1409]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/71
---
1. Die Fahrerin öffnet die App.
2. Die Fahrerin übernimmt die Reservierung.
