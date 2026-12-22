---
id: 1516
type: test_case
title: Fahrer zur Tatzeit aus der Buchung
preconditions: Fall „N-TE 107, 03.03.2026, 14:37 Uhr“. Buchung von „fahrer-02“ für „N-TE 107“ von 7:10 bis 15:45 Uhr; Buchung von „fahrerin-01“ ab 15:50 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „fahrer-02“ mit der Rolle Fahrer.
expected_result: Die App nennt die Buchung von „fahrer-02“. Nach der Zuordnung kommt innerhalb von 5 Minuten eine Nachricht für „fahrer-02“ an. Nach seiner Antwort steht der Fall auf „Fahrer ermittelt“.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1355]
  verifies: [1445, 1446, 1447, 1448]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
1. Die Fuhrparkleitung öffnet den Fall.
2. Die Fuhrparkleitung ordnet den Fall „fahrer-02“ zu.
3. Der Fahrer antwortet „Ich bin gefahren“.
