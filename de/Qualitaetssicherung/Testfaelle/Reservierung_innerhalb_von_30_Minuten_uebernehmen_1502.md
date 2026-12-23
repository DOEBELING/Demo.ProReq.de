---
id: 1502
type: test_case
title: Reservierung innerhalb von 30 Minuten übernehmen
preconditions: Für das Testkonto „fahrerin-01“ ist „N-TE 107“ ab 6:30 Uhr reserviert. Die Uhr der Testumgebung steht auf 6:45 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1331]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/71
---
1. **App öffnen.** fahrerin-01 öffnet die App (RQ#1408).
   - Erwartet: Die Reservierung steht über den freien Fahrzeugen.
2. **Reservierung übernehmen.** fahrerin-01 übernimmt die Reservierung (RQ#1409).
   - Erwartet: Die Reservierung ist eine laufende Buchung, und die App zeigt Haken 12.
