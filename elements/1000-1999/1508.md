---
id: 1508
type: test_case
title: Überfälliges Fahrzeug verlängern
preconditions: Die Buchung von „N-TE 107“ endete um 17:00 Uhr. Die Uhr steht auf 17:29 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin; neues Ende 18:30 Uhr.
expected_result: Um 17:29 Uhr ist „N-TE 107“ nicht markiert, ab 17:30 Uhr als überfällig. Nach der Verlängerung endet die Buchung um 18:30 Uhr, und die Markierung ist weg.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1341]
  verifies: [1425, 1426]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/73
---
1. Die Disponentin öffnet die Übersicht um 17:29 Uhr.
2. Die Uhr springt auf 17:30 Uhr.
3. Die Disponentin verschiebt das Ende auf 18:30 Uhr.
