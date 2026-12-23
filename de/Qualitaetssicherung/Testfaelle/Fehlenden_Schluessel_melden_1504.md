---
id: 1504
type: test_case
title: Fehlenden Schlüssel melden
preconditions: Die Fahrerin hat „N-TE 107“ gebucht, aber noch nicht übernommen.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Testkonto „dispo-01“ mit der Rolle Disponentin.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1333]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/72
---
1. **Schlüssel melden.** fahrerin-01 meldet den fehlenden Schlüssel (RQ#1412, RQ#1413).
   - Erwartet: Die Buchung ist beendet, „N-TE 107“ ist gesperrt.
2. **Eine Minute warten.** dispo-01 wartet eine Minute, ohne die Übersicht neu zu laden (RQ#1414).
   - Erwartet: Beim Mock des Push-Dienstes kommt innerhalb einer Minute eine Nachricht für „dispo-01“ an.
