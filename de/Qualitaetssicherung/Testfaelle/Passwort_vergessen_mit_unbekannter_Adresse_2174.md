---
id: 2174
type: test_case
title: Passwort vergessen mit unbekannter Adresse
preconditions: „kunde-01@wackelzahn.example“ hat einen Zugang, „fremd-01@wackelzahn.example“ nicht.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: E-Mail-Adressen „kunde-01@wackelzahn.example“ und „fremd-01@wackelzahn.example“.
expected_result: In Schritt 1 und in Schritt 2 zeigt das Kundenportal denselben Text. In Schritt 3 liegt nur bei „kunde-01@wackelzahn.example“ eine E-Mail mit einem Link.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2155]
  verifies: [2168]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. Der Tester fordert für „kunde-01@wackelzahn.example“ ein neues Passwort an.
2. Der Tester fordert für „fremd-01@wackelzahn.example“ ein neues Passwort an.
3. Der Tester öffnet beide Postfächer.
