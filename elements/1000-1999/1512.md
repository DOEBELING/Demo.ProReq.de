---
id: 1512
type: test_case
title: Anhörungsbogen erfassen
preconditions: Kein Fall zum Kennzeichen „N-TE 107“. Eingangsdatum 17.03.2026.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: 'Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testfoto „anhoerung-01.jpg“: „N-TE 107“, 03.03.2026, 14:37 Uhr, Fürth, 23 km/h zu schnell.'
expected_result: Die App zeigt die vier Angaben des Testfotos und die Frist 24.03.2026. Der Fall hat das Foto als Beleg, Byte für Byte gleich dem Testfoto.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1350]
  verifies: [1435, 1436, 1437, 1438, 1439]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/75
---
1. Die Fuhrparkleitung lädt „anhoerung-01.jpg“ hoch.
2. Die Fuhrparkleitung prüft die Angaben und speichert den Fall.
3. Der Tester lädt den Beleg herunter und vergleicht die Prüfsumme.
