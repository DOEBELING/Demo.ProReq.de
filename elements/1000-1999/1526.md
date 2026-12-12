---
id: 1526
type: test_case
title: Anmelden mit Firmenkonto und Rolle
preconditions: Im Mock des Firmenkontos hat „fahrerin-01“ die Rolle Fahrerin und „dispo-01“ die Rolle Disponentin.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Testkonto „dispo-01“ mit der Rolle Disponentin.
expected_result: Die Fahrerin sieht die Buchung, aber keine Übersicht mit Namen. Die Disponentin sieht die Übersicht mit Namen.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1380]
  verifies: [1476]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. Die Fahrerin meldet sich an.
2. Die Disponentin meldet sich an.
