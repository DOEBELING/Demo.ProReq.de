---
id: 2134
type: test_case
title: Falsche Kostenstelle berichtigen
preconditions: Die Position zu „A-1007“ hat die Kostenstelle „Zahnersatz“.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“ und „buchhaltung-01“; richtige Kostenstelle „Prothetik“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2112]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
1. „kunde-01“ stellt zur Position „A-1007“ die Frage nach der Kostenstelle.
2. „buchhaltung-01“ öffnet die Frage.
3. „buchhaltung-01“ ändert die Kostenstelle auf „Prothetik“.

- Erwartet: In Schritt 2 stehen die Frage und „A-1007“ zusammen da. Nach Schritt 3 hat „kunde-01“ eine Nachricht, und die Position zeigt „Prothetik“ (RQ#2125, RQ#2126, RQ#2127, RQ#2128).
