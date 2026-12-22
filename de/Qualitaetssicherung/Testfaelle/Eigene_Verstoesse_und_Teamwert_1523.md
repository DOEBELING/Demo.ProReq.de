---
id: 1523
type: test_case
title: Eigene Verstöße und Teamwert
preconditions: 'Wie in der Monatsauswertung: „fahrer-02“ hat 4 Verstöße im März 2027, der Teamwert ist 0,6.'
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrer-02“.
expected_result: Der Fahrer sieht seine 4 Verstöße mit Tatzeit, Tatort und Betrag und den Teamwert 0,6, aber keinen fremden Verstoß.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1370]
  verifies: [1467, 1465]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/79
---
1. Der Fahrer öffnet seine Verstöße.
2. Der Fahrer wählt März 2027.
