---
id: 2099
type: test_case
title: Stand und Empfänger einer Sendung sehen
preconditions: „A-1005“ ist seit 11:12 Uhr abgeholt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“ mit einer E-Mail-Adresse der Testumgebung; Empfängerin „Dr. Muster“.
expected_result: In Schritt 1 steht „abgeholt, 11:12 Uhr“ da. Nach Schritt 2 kommt eine E-Mail zur Zustellung an. In Schritt 3 stehen „Dr. Muster“ und die Uhrzeit der Zustellung da.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2066]
  verifies: [2088, 2089, 2090]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „kunde-01“ öffnet „A-1005“.
2. „fahrerin-01“ meldet die Zustellung mit der Unterschrift von „Dr. Muster“.
3. „kunde-01“ öffnet „A-1005“ noch einmal.
