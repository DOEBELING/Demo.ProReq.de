---
id: 1505
type: test_case
title: Fahrzeug für eine Fahrerin reservieren
preconditions: Testtag 10.11.2026, 5:50 Uhr. „N-TE 107“ ist ab 6:30 Uhr frei.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin; Beginn 10.11.2026, 6:30 Uhr, und als Grenzwert 11.11.2026, 6:30 Uhr; Fahrerin „fahrerin-01“.
expected_result: Die Reservierung für den 10.11. wird gespeichert, und beim Mock des Push-Dienstes kommt innerhalb einer Minute eine Nachricht für „fahrerin-01“ an. Den Beginn am 11.11. bietet die App nicht an.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1335]
  verifies: [1415, 1416, 1417, 1418]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/72
---
1. Die Disponentin wählt den Beginn 11.11.2026, 6:30 Uhr.
2. Die Disponentin wählt den Beginn 10.11.2026, 6:30 Uhr.
3. Die Disponentin wählt „N-TE 107“ und die Fahrerin.
4. Die Disponentin speichert die Reservierung.
