---
id: 1501
type: test_case
title: Überschneidende Buchung wird abgelehnt
preconditions: „N-TE 107“ ist für eine andere Fahrerin von 8:00 bis 12:00 Uhr reserviert.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; gewünschte Buchungen 6:40–8:00 Uhr, 6:40–8:01 Uhr und 12:00–14:00 Uhr.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1330]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. **Mit Überschneidung buchen.** fahrerin-01 bucht „N-TE 107“ von 6:40 bis 8:01 Uhr (RQ#1405).
   - Erwartet: Die App lehnt die Buchung mit dem Hinweis auf die Reservierung ab.
2. **Bis zur Reservierung buchen.** fahrerin-01 bucht „N-TE 107“ von 6:40 bis 8:00 Uhr.
   - Erwartet: Die App speichert die Buchung.
3. **Nach der Reservierung buchen.** Eine zweite Fahrerin bucht „N-TE 107“ von 12:00 bis 14:00 Uhr.
   - Erwartet: Die App speichert die Buchung.
