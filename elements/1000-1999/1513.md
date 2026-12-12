---
id: 1513
type: test_case
title: Unlesbares Foto führt zur Eingabe von Hand
preconditions: Der Mock der Texterkennung findet im Testfoto keine Tatzeit und antwortet erst nach 60 Sekunden.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: 'Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testfoto „verwackelt-01.jpg“; Angaben von Hand: „N-TE 107“, 03.03.2026, 14:37 Uhr, Fürth, 23 km/h zu schnell.'
expected_result: Höchstens 10 Sekunden nach dem Hochladen zeigt die App den Hinweis und die Felder für die Eingabe von Hand. Der Fall wird mit den eingetippten Angaben gespeichert.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1351]
  verifies: [1440, 1441]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/75
---
1. Die Fuhrparkleitung lädt „verwackelt-01.jpg“ hoch.
2. Der Tester misst die Zeit bis zum Hinweis.
3. Die Fuhrparkleitung tippt die Angaben ein und speichert.
