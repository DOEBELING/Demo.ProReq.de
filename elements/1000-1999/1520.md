---
id: 1520
type: test_case
title: Bußgeld einer Privatfahrt
preconditions: Fall von „fahrer-02“ auf einer Buchung mit Zweck Privatfahrt; Bußgeld 70 €.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Mock der Lohnbuchhaltung.
expected_result: Der Fall zeigt „Privatfahrt“. Der Mock der Lohnbuchhaltung erhält genau einen Abzug über 70 € für „fahrer-02“.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1361]
  verifies: [1458, 1459]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/78
---
1. Die Fuhrparkleitung öffnet den Fall.
2. Die Fuhrparkleitung hält das Versanddatum fest.
