---
id: 2095
type: test_case
title: Volles Zeitfenster führt zum nächsten freien
preconditions: Testtag 04.05.2027, 10:20 Uhr. Das Zeitfenster 11:00 bis 11:30 Uhr ist voll, 11:30 bis 12:00 Uhr ist frei.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“; Strecke Fürth–Erlangen; Umschlag.
expected_result: Nach Schritt 1 nennt das Kundenportal 11:30 bis 12:00 Uhr. Nach Schritt 2 steht dieses Zeitfenster im Kurierauftrag.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2062]
  verifies: [2076]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „kunde-01“ wählt das Zeitfenster 11:00 bis 11:30 Uhr.
2. „kunde-01“ nimmt das genannte Zeitfenster an.
