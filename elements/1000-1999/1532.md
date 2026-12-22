---
id: 1532
type: test_case
title: Fremde Verstöße bleiben verborgen
preconditions: Für „fahrerin-03“ und „fahrer-04“ sind je zwei Tempoverstöße im November 2026 erfasst.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „fahrerin-03“ und „fahrer-04“.
expected_result: „fahrerin-03“ sieht nur die eigenen zwei Verstöße und den Teamwert. Ein Aufruf der Verstöße von „fahrer-04“ über die Schnittstelle gibt „keine Berechtigung“ zurück.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1644]
  verifies: [1644]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. „fahrerin-03“ öffnet die eigenen Verstöße.
2. Das Testwerkzeug ruft mit dem Token von „fahrerin-03“ die Verstöße von „fahrer-04“ ab.
