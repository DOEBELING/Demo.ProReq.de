---
id: 1519
type: test_case
title: Fahrer fristgerecht benennen
preconditions: 'Bestätigter Fall von „fahrer-02“ mit Frist 24.03.2026. Stammdaten: Musterweg 1, 90402 Nürnberg.'
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Versanddatum 19.03.2026; Testkonto „buchhaltung-01“.
expected_result: Die Antwort enthält Name und Anschrift aus den Stammdaten. Der Fall zeigt das Versanddatum 19.03.2026. „buchhaltung-01“ hat eine Nachricht mit Beleg.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1360]
  verifies: [1455, 1456, 1457]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/78
---
1. Die Fuhrparkleitung öffnet den Fall.
2. Die Fuhrparkleitung erstellt die Antwort.
3. Die Fuhrparkleitung hält das Versanddatum fest.
