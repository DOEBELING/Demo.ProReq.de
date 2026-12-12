---
id: 1515
type: test_case
title: Strafzettel von der Fahrerin
preconditions: Der Eingang der Fuhrparkleitung ist leer.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testfoto „verwarnung-01.jpg“.
expected_result: Im Eingang der Fuhrparkleitung liegt ein Foto mit „fahrerin-01“ als Absenderin.
effectivity: "<=v1"
status: pre_approved
links:
  belongs_to: [1353]
  verifies: [1443, 1444]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/76
---
1. Die Fahrerin fotografiert „verwarnung-01.jpg“ und schickt es.
2. Die Fuhrparkleitung öffnet ihren Eingang.
