---
id: 1511
type: test_case
title: Erinnerung an die Rückgabe
preconditions: Die Buchung von „N-TE 107“ endete um 17:00 Uhr und ist noch laufend.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1347]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/74
---
1. **Kurz vor der Erinnerung.** Die Uhr der Testumgebung springt auf 17:14 Uhr.
   - Erwartet: Es kommt keine Nachricht an.
2. **Erinnerung auslösen.** Die Uhr springt auf 17:15 Uhr (RQ#1432).
   - Erwartet: Beim Mock des Push-Dienstes kommt genau eine Nachricht für „fahrerin-01“ an.
