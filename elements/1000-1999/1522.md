---
id: 1522
type: test_case
title: Monatsauswertung mit Namen nur für die Fuhrparkleitung
preconditions: Im März 2027 gibt es 10 Testkonten mit der Rolle Fahrerin oder Fahrer und 6 bestätigte Tempoverstöße; „fahrer-02“ hat 4.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
expected_result: Die Fuhrparkleitung sieht „fahrer-02“ mit 4 Verstößen oben und den Teamwert 0,6. Die Fahrerin sieht keine Rangliste.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1365]
  verifies: [1462, 1463, 1465]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/79
---
1. Die Fuhrparkleitung wählt März 2027.
2. Die Fahrerin versucht, die Monatsauswertung zu öffnen.
