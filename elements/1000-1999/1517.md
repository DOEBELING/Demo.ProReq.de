---
id: 1517
type: test_case
title: Keine Buchung zur Tatzeit
preconditions: 'Fall „N-TE 103, 09.03.2026, 6:52 Uhr“. Buchungen von „N-TE 103“: bis 6:00 Uhr und ab 9:30 Uhr.'
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „dispo-01“ mit der Rolle Disponentin.
expected_result: Die App zeigt „keine Buchung zur Tatzeit“ und die Buchungen bis 6:00 Uhr und ab 9:30 Uhr. Die Rückfrage erscheint bei „dispo-01“.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1356]
  verifies: [1449, 1450]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
1. Die Fuhrparkleitung öffnet den Fall.
2. Die Fuhrparkleitung schickt eine Rückfrage an die Disposition.
