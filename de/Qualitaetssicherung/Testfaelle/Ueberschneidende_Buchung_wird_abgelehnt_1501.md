---
id: 1501
type: test_case
title: Überschneidende Buchung wird abgelehnt
preconditions: „N-TE 107“ ist für eine andere Fahrerin von 8:00 bis 12:00 Uhr reserviert.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; gewünschte Buchungen 6:40–8:00 Uhr, 6:40–8:01 Uhr und 12:00–14:00 Uhr.
expected_result: Die Buchungen 6:40–8:00 Uhr und 12:00–14:00 Uhr werden gespeichert. Die Buchung 6:40–8:01 Uhr lehnt die App mit dem Hinweis auf die Reservierung ab.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1330]
  verifies: [1405]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. Die Fahrerin bucht „N-TE 107“ von 6:40 bis 8:01 Uhr.
2. Die Fahrerin bucht „N-TE 107“ von 6:40 bis 8:00 Uhr.
3. Eine zweite Fahrerin bucht „N-TE 107“ von 12:00 bis 14:00 Uhr.
