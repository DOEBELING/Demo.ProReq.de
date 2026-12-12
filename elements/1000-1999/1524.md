---
id: 1524
type: test_case
title: Am Schutzengel teilnehmen und austreten
preconditions: Das Testkonto „fahrerin-01“ nimmt nicht teil.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
expected_result: Nach der Anmeldung nimmt die Fahrerin teil; nach dem Austritt ist sie nicht mehr unter den Kandidaten der Fuhrparkleitung.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1371]
  verifies: [1469, 1470]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/80
---
1. Die Fahrerin meldet sich an.
2. Die Fahrerin beendet die Teilnahme.
3. Die Fuhrparkleitung öffnet die Kandidaten.
