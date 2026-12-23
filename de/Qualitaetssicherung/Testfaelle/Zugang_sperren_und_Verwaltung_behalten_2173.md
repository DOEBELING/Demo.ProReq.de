---
id: 2173
type: test_case
title: Zugang sperren und Verwaltung behalten
preconditions: „kunde-01“ hat als Einziger das Recht „Zugänge verwalten“. „kunde-03“ gehört zur selben Firma und ist angemeldet.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“ und „kunde-03“.
expected_result: Spätestens eine Minute nach Schritt 1 ist die Sitzung von „kunde-03“ beendet. In Schritt 2 lehnt das Kundenportal die Anmeldung ab. In Schritt 3 lehnt es das Sperren ab und nennt den Grund.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2154]
  verifies: [2166, 2167]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. „kunde-01“ sperrt den Zugang „kunde-03“.
2. „kunde-03“ versucht, sich neu anzumelden.
3. „kunde-01“ versucht, den eigenen Zugang zu sperren.
