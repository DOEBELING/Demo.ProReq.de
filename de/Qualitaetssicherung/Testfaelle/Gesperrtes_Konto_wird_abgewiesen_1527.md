---
id: 1527
type: test_case
title: Gesperrtes Konto wird abgewiesen
preconditions: Das Testkonto „aushilfe-01“ ist angemeldet. Der Mock des Firmenkontos sperrt es um 12:00 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „aushilfe-01“.
expected_result: Spätestens um 12:05 Uhr ist die Sitzung beendet, und eine neue Anmeldung wird mit Hinweis auf die Disposition abgelehnt.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1381]
  verifies: [1478]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. Der Mock sperrt das Konto.
2. Die Aushilfe versucht um 12:05 Uhr, sich anzumelden.
