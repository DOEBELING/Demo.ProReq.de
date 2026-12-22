---
id: 2098
type: test_case
title: Zweiter Versuch nach geschlossener Tür
preconditions: „A-1004“ ist abgeholt und gehört zur Tour von „fahrerin-01“.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „fahrerin-01“ und „kunde-01“; Grund „geschlossen“.
expected_result: Nach Schritt 1 zeigt das Kundenportal „nicht zugestellt“ mit dem Grund und zwei Möglichkeiten. Nach Schritt 2 zeigt die Fuhrpark-App „zweiter Versuch, 14:00 Uhr“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2065]
  verifies: [2085, 2086, 2087]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „fahrerin-01“ meldet, dass die Praxis geschlossen ist.
2. „kunde-01“ wählt den zweiten Versuch um 14:00 Uhr.
