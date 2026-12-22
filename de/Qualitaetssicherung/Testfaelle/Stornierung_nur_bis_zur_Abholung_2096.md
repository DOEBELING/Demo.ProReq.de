---
id: 2096
type: test_case
title: Stornierung nur bis zur Abholung
preconditions: 'Zwei Kurieraufträge: „A-1001“ ist beauftragt, „A-1002“ ist abgeholt.'
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“.
expected_result: Nach Schritt 1 ist „A-1001“ storniert, und das Kundenportal nennt 0 €. In Schritt 2 lässt sich „A-1002“ nicht stornieren. In Schritt 3 steht „A-1001“ als entfallen in der Liste.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2063]
  verifies: [2077, 2078, 2079]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „kunde-01“ storniert „A-1001“.
2. „kunde-01“ versucht, „A-1002“ zu stornieren.
3. „dispo-01“ öffnet die Liste der Kurieraufträge.
