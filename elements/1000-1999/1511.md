---
id: 1511
type: test_case
title: Erinnerung an die Rückgabe
preconditions: Die Buchung von „N-TE 107“ endete um 17:00 Uhr und ist noch laufend.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
expected_result: Um 17:14 Uhr kommt keine Nachricht, um 17:15 Uhr genau eine Nachricht für „fahrerin-01“ beim Mock des Push-Dienstes an.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1347]
  verifies: [1432]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/74
---
1. Die Uhr der Testumgebung springt auf 17:14 Uhr.
2. Die Uhr springt auf 17:15 Uhr.
