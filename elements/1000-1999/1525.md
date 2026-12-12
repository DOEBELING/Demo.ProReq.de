---
id: 1525
type: test_case
title: Schutzengel wählen und zeigen
preconditions: Im März 2027 nehmen 3 Testkonten teil; eines hat 0 Verstöße, zwei haben je 1.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026 (0 Verstöße).
expected_result: Die Kandidatenliste nennt nur „fahrerin-01“. Nach der Wahl sehen alle Testkonten sie als Schutzengel des Monats.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1375]
  verifies: [1471, 1472]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/80
---
1. Die Fuhrparkleitung öffnet die Kandidaten.
2. Die Fuhrparkleitung wählt „fahrerin-01“.
3. Ein zweites Testkonto öffnet die App.
