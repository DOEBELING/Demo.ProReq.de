---
id: 1532
type: test_case
title: Fremde Verstöße bleiben verborgen
preconditions: Für „fahrerin-03“ und „fahrer-04“ sind je zwei Tempoverstöße im November 2026 erfasst.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „fahrerin-03“ und „fahrer-04“.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1644]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. **Eigene Verstöße öffnen.** fahrerin-03 öffnet die eigenen Verstöße.
   - Erwartet: fahrerin-03 sieht nur die eigenen zwei Verstöße und den Teamwert.
2. **Fremde Verstöße abrufen.** Das Testwerkzeug ruft mit dem Token von „fahrerin-03“ die Verstöße von „fahrer-04“ über die Schnittstelle ab (RQ#1644).
   - Erwartet: Die Schnittstelle gibt „keine Berechtigung“ zurück.
