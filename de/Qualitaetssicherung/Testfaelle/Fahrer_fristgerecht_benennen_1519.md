---
id: 1519
type: test_case
title: Fahrer fristgerecht benennen
preconditions: 'Bestätigter Fall von „fahrer-02“ mit Frist 24.03.2026. Stammdaten: Musterweg 1, 90402 Nürnberg.'
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Versanddatum 19.03.2026; Testkonto „buchhaltung-01“.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1360]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/78
---
1. **Fall öffnen.** fuhrpark-01 öffnet den Fall.
2. **Antwort erstellen.** fuhrpark-01 erstellt die Antwort (RQ#1455).
   - Erwartet: Die Antwort enthält Name und Anschrift aus den Stammdaten.
3. **Versanddatum festhalten.** fuhrpark-01 hält das Versanddatum fest (RQ#1456, RQ#1457).
   - Erwartet: Der Fall zeigt das Versanddatum 19.03.2026. „buchhaltung-01“ hat eine Nachricht mit Beleg.
