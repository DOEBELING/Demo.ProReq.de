---
id: 1517
type: test_case
title: Keine Buchung zur Tatzeit
preconditions: 'Fall „N-TE 103, 09.03.2026, 6:52 Uhr“. Buchungen von „N-TE 103“: bis 6:00 Uhr und ab 9:30 Uhr.'
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „dispo-01“ mit der Rolle Disponentin.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1356]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
1. **Fall öffnen.** fuhrpark-01 öffnet den Fall (RQ#1449).
   - Erwartet: Die App zeigt „keine Buchung zur Tatzeit“ und die Buchungen bis 6:00 Uhr und ab 9:30 Uhr.
2. **Rückfrage schicken.** fuhrpark-01 schickt eine Rückfrage an die Disposition (RQ#1450).
   - Erwartet: Die Rückfrage erscheint bei „dispo-01“.
