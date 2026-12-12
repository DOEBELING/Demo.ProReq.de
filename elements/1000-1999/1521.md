---
id: 1521
type: test_case
title: Warnung drei Arbeitstage vor Fristende
preconditions: Offener Fall mit Frist Dienstag, 24.03.2026.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Uhr der Testumgebung am 18.03. und am 19.03.2026, je 8:00 Uhr.
expected_result: Am 18.03. kommt keine Warnung. Am 19.03. kommt genau eine Nachricht für „fuhrpark-01“ beim Mock des Push-Dienstes an.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1362]
  verifies: [1460]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/78
---
1. Die Uhr springt auf den 18.03.2026, 8:00 Uhr.
2. Die Uhr springt auf den 19.03.2026, 8:00 Uhr.
