---
id: 1508
type: test_case
title: Überfälliges Fahrzeug verlängern
preconditions: Die Buchung von „N-TE 107“ endete um 17:00 Uhr. Die Uhr steht auf 17:29 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin; neues Ende 18:30 Uhr.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1341]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/73
---
1. **Übersicht öffnen.** dispo-01 öffnet die Übersicht um 17:29 Uhr.
   - Erwartet: „N-TE 107“ ist nicht markiert.
2. **Uhr weiterstellen.** Die Uhr springt auf 17:30 Uhr (RQ#1425).
   - Erwartet: „N-TE 107“ ist als überfällig markiert.
3. **Ende verschieben.** dispo-01 verschiebt das Ende auf 18:30 Uhr (RQ#1426).
   - Erwartet: Die Buchung endet um 18:30 Uhr, und die Markierung ist weg.
