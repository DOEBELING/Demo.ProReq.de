---
id: 1504
type: test_case
title: Fehlenden Schlüssel melden
preconditions: Die Fahrerin hat „N-TE 107“ gebucht, aber noch nicht übernommen.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Testkonto „dispo-01“ mit der Rolle Disponentin.
expected_result: Die Buchung ist beendet, „N-TE 107“ ist gesperrt. Beim Mock des Push-Dienstes kommt innerhalb einer Minute eine Nachricht für „dispo-01“ an.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1333]
  verifies: [1412, 1413, 1414]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/72
---
1. Die Fahrerin meldet den fehlenden Schlüssel.
2. Die Disponentin wartet eine Minute, ohne die Übersicht neu zu laden.
