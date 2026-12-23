---
id: 1527
type: test_case
title: Gesperrtes Konto wird abgewiesen
preconditions: Das Testkonto „aushilfe-01“ ist angemeldet. Der Mock des Firmenkontos sperrt es um 12:00 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „aushilfe-01“.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1381]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. **Konto sperren.** Der Mock sperrt das Konto um 12:00 Uhr.
   - Erwartet: Spätestens um 12:05 Uhr ist die Sitzung beendet.
2. **Neu anmelden.** aushilfe-01 versucht um 12:05 Uhr, sich anzumelden (RQ#1478).
   - Erwartet: Die App lehnt die Anmeldung mit Hinweis auf die Disposition ab.
