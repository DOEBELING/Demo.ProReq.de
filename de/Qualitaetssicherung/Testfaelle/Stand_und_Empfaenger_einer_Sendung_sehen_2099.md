---
id: 2099
type: test_case
title: Stand und Empfänger einer Sendung sehen
preconditions: „A-1005“ ist seit 11:12 Uhr abgeholt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“ mit einer E-Mail-Adresse der Testumgebung; Empfängerin „Dr. Muster“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2066]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. **Sendung öffnen.** „kunde-01“ öffnet „A-1005“ (RQ#2088).
   - Erwartet: „abgeholt, 11:12 Uhr“ steht da.
2. **Zustellung melden.** „fahrerin-01“ meldet die Zustellung mit der Unterschrift von „Dr. Muster“ (RQ#2089).
   - Erwartet: Eine E-Mail zur Zustellung kommt an.
3. **Sendung erneut öffnen.** „kunde-01“ öffnet „A-1005“ noch einmal (RQ#2090).
   - Erwartet: „Dr. Muster“ und die Uhrzeit der Zustellung stehen da.
