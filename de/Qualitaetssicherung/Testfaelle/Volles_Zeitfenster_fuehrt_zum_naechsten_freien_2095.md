---
id: 2095
type: test_case
title: Volles Zeitfenster führt zum nächsten freien
preconditions: Testtag 04.05.2027, 10:20 Uhr. Das Zeitfenster 11:00 bis 11:30 Uhr ist voll, 11:30 bis 12:00 Uhr ist frei.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“; Strecke Fürth–Erlangen; Umschlag.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2062]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. **Volles Zeitfenster wählen.** „kunde-01“ wählt das Zeitfenster 11:00 bis 11:30 Uhr (RQ#2076).
   - Erwartet: Das Kundenportal nennt 11:30 bis 12:00 Uhr.
2. **Freies Zeitfenster annehmen.** „kunde-01“ nimmt das genannte Zeitfenster an.
   - Erwartet: Dieses Zeitfenster steht im Kurierauftrag.
