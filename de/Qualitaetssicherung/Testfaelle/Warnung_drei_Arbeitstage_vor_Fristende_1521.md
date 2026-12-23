---
id: 1521
type: test_case
title: Warnung drei Arbeitstage vor Fristende
preconditions: Offener Fall mit Frist Dienstag, 24.03.2026.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Uhr der Testumgebung am 18.03. und am 19.03.2026, je 8:00 Uhr.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1362]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/78
---
1. **Vier Arbeitstage vorher.** Die Uhr springt auf den 18.03.2026, 8:00 Uhr.
   - Erwartet: Es kommt keine Warnung an.
2. **Drei Arbeitstage vorher.** Die Uhr springt auf den 19.03.2026, 8:00 Uhr (RQ#1460).
   - Erwartet: Beim Mock des Push-Dienstes kommt genau eine Nachricht für „fuhrpark-01“ an.
