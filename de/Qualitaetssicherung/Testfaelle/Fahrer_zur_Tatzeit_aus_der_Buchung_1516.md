---
id: 1516
type: test_case
title: Fahrer zur Tatzeit aus der Buchung
preconditions: Fall „N-TE 107, 03.03.2026, 14:37 Uhr“. Buchung von „fahrer-02“ für „N-TE 107“ von 7:10 bis 15:45 Uhr; Buchung von „fahrerin-01“ ab 15:50 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „fahrer-02“ mit der Rolle Fahrer.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1355]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
1. **Fall öffnen.** fuhrpark-01 öffnet den Fall (RQ#1445).
   - Erwartet: Die App nennt die Buchung von „fahrer-02“.
2. **Fall zuordnen.** fuhrpark-01 ordnet den Fall „fahrer-02“ zu (RQ#1446, RQ#1447).
   - Erwartet: Innerhalb von 5 Minuten kommt eine Nachricht für „fahrer-02“ an.
3. **Fahrt bestätigen.** fahrer-02 antwortet „Ich bin gefahren“ (RQ#1448).
   - Erwartet: Der Fall steht auf „Fahrer ermittelt“.
