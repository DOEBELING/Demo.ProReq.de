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
1. **Frage stellen.** „kunde-01“ stellt zur Position „A-1007“ die Frage nach der Kostenstelle (RQ#2125).
2. **Frage öffnen.** „buchhaltung-01“ öffnet die Frage (RQ#2126).
   - Erwartet: Die Frage und „A-1007“ stehen zusammen da.
3. **Kostenstelle ändern.** „buchhaltung-01“ ändert die Kostenstelle auf „Prothetik“ (RQ#2127, RQ#2128).
   - Erwartet: „kunde-01“ hat eine Nachricht, und die Position zeigt „Prothetik“.
