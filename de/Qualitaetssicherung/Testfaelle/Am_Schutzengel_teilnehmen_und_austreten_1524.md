---
id: 1524
type: test_case
title: Am Schutzengel teilnehmen und austreten
preconditions: Das Testkonto „fahrerin-01“ nimmt nicht teil.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1371]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/80
---
1. **Teilnahme anmelden.** fahrerin-01 meldet sich an (RQ#1469).
   - Erwartet: fahrerin-01 nimmt teil.
2. **Teilnahme beenden.** fahrerin-01 beendet die Teilnahme (RQ#1470).
3. **Kandidaten öffnen.** Die Fuhrparkleitung öffnet die Kandidaten.
   - Erwartet: fahrerin-01 ist nicht mehr unter den Kandidaten.
