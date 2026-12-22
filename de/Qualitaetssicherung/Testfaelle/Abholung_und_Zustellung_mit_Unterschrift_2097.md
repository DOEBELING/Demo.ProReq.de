---
id: 2097
type: test_case
title: Abholung und Zustellung mit Unterschrift
preconditions: „A-1003“ gehört zur Tour von „fahrerin-01“ und ist beauftragt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „fahrerin-01“ und „kunde-01“; Empfängerin „Dr. Muster“.
expected_result: In Schritt 1 stehen Abholort, Zielort und Zeitfenster da. Nach Schritt 2 zeigt das Kundenportal in höchstens einer Minute „abgeholt“. In Schritt 3 verlangt die Fuhrpark-App die Unterschrift. Nach Schritt 4 zeigt das Kundenportal „zugestellt“ und „Dr. Muster“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2064]
  verifies: [2080, 2081, 2082, 2083, 2084]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „fahrerin-01“ öffnet die Kurieraufträge der Tour.
2. „fahrerin-01“ meldet die Abholung von „A-1003“.
3. „fahrerin-01“ meldet die Zustellung ohne Unterschrift.
4. „Dr. Muster“ unterschreibt, und „fahrerin-01“ meldet die Zustellung noch einmal.
