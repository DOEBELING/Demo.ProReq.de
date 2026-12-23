---
id: 2098
type: test_case
title: Zweiter Versuch nach geschlossener Tür
preconditions: „A-1004“ ist abgeholt und gehört zur Tour von „fahrerin-01“.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „fahrerin-01“ und „kunde-01“; Grund „geschlossen“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2065]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. **Geschlossene Praxis melden.** „fahrerin-01“ meldet, dass die Praxis geschlossen ist (RQ#2085).
   - Erwartet: Das Kundenportal zeigt „nicht zugestellt“ mit dem Grund und zwei Möglichkeiten.
2. **Zweiten Versuch wählen.** „kunde-01“ wählt den zweiten Versuch um 14:00 Uhr (RQ#2086, RQ#2087).
   - Erwartet: Die Fuhrpark-App zeigt „zweiter Versuch, 14:00 Uhr“.
