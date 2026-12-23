---
id: 2096
type: test_case
title: Stornierung nur bis zur Abholung
preconditions: 'Zwei Kurieraufträge: „A-1001“ ist beauftragt, „A-1002“ ist abgeholt.'
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2063]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. **Vor Abholung stornieren.** „kunde-01“ storniert „A-1001“ (RQ#2077, RQ#2078).
   - Erwartet: „A-1001“ ist storniert, und das Kundenportal nennt 0 €.
2. **Nach Abholung stornieren.** „kunde-01“ versucht, „A-1002“ zu stornieren (RQ#2077).
   - Erwartet: „A-1002“ lässt sich nicht stornieren.
3. **Liste öffnen.** „dispo-01“ öffnet die Liste der Kurieraufträge (RQ#2079).
   - Erwartet: „A-1001“ steht als entfallen in der Liste.
