---
id: 1515
type: test_case
title: Strafzettel von der Fahrerin
preconditions: Der Eingang der Fuhrparkleitung ist leer.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testfoto „verwarnung-01.jpg“.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1353]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/76
---
1. **Strafzettel schicken.** fahrerin-01 fotografiert „verwarnung-01.jpg“ und schickt es (RQ#1443).
2. **Eingang öffnen.** fuhrpark-01 öffnet den Eingang (RQ#1444).
   - Erwartet: Im Eingang liegt ein Foto mit „fahrerin-01“ als Absenderin.
