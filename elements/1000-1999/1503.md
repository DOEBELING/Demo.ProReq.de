---
id: 1503
type: test_case
title: Kein Fahrzeug frei, Nachricht bei Rückgabe
preconditions: Alle 38 Fahrzeuge sind gebucht. Die Buchung von „N-TE 103“ endet als erste um 7:15 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Rückgabe von „N-TE 103“ um 7:12 Uhr durch ein zweites Testkonto.
expected_result: Die App nennt „N-TE 103“ um 7:15 Uhr. Um 7:12 Uhr kommt beim Mock des Push-Dienstes genau eine Nachricht für „fahrerin-01“ an.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1332]
  verifies: [1410, 1411]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/71
---
1. Die Fahrerin öffnet die Liste der freien Fahrzeuge.
2. Die Fahrerin bittet um eine Nachricht für „N-TE 103“.
3. Das zweite Testkonto gibt „N-TE 103“ zurück.
