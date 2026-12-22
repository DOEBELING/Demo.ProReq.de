---
id: 1510
type: test_case
title: Schaden mit Fotos melden
preconditions: Die Fahrerin gibt „N-TE 107“ zurück.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; sechs Testfotos von je 2 MB.
expected_result: Die App nimmt fünf Fotos an und lehnt das sechste ab. Die Fuhrparkleitung hat am selben Tag eine Nachricht mit fünf Fotos.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1346]
  verifies: [1430, 1431]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/74
---
1. Die Fahrerin meldet einen Schaden.
2. Die Fahrerin fügt sechs Fotos hinzu.
3. Die Fahrerin sendet die Meldung.
