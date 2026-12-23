---
id: 1520
type: test_case
title: Bußgeld einer Privatfahrt
preconditions: Fall von „fahrer-02“ auf einer Buchung mit Zweck Privatfahrt; Bußgeld 70 €.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Mock der Lohnbuchhaltung.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1361]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/78
---
1. **Fall öffnen.** fuhrpark-01 öffnet den Fall (RQ#1458).
   - Erwartet: Der Fall zeigt „Privatfahrt“.
2. **Versanddatum festhalten.** fuhrpark-01 hält das Versanddatum fest (RQ#1459).
   - Erwartet: Der Mock der Lohnbuchhaltung erhält genau einen Abzug über 70 € für „fahrer-02“.
