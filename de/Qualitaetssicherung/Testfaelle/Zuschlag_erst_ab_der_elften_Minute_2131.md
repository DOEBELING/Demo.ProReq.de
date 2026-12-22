---
id: 2131
type: test_case
title: Zuschlag erst ab der elften Minute
preconditions: „A-1006“ und „A-1007“ gehören zur Tour von „fahrerin-01“ und sind beauftragt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“; Wartezeit 9 Minuten und 14 Minuten.
expected_result: Nach Schritt 1 steht an „A-1006“ eine Wartezeit von 9 Minuten ohne Zuschlag. Nach Schritt 2 stehen an „A-1007“ 14 Minuten und ein Zuschlag.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2109]
  verifies: [2113, 2114]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
1. „fahrerin-01“ erfasst an „A-1006“ 9 Minuten Wartezeit.
2. „fahrerin-01“ erfasst an „A-1007“ 14 Minuten Wartezeit.
