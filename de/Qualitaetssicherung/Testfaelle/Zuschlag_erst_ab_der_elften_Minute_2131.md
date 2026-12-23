---
id: 2131
type: test_case
title: Zuschlag erst ab der elften Minute
preconditions: „A-1006“ und „A-1007“ gehören zur Tour von „fahrerin-01“ und sind beauftragt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“; Wartezeit 9 Minuten und 14 Minuten.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2109]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
1. **Kurze Wartezeit erfassen.** „fahrerin-01“ erfasst an „A-1006“ 9 Minuten Wartezeit (RQ#2113).
   - Erwartet: An „A-1006“ steht eine Wartezeit von 9 Minuten ohne Zuschlag.
2. **Lange Wartezeit erfassen.** „fahrerin-01“ erfasst an „A-1007“ 14 Minuten Wartezeit (RQ#2114).
   - Erwartet: An „A-1007“ stehen 14 Minuten und ein Zuschlag.
