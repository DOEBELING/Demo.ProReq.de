---
id: 1531
type: test_case
title: "Zweiter Faktor bei der Anmeldung"
preconditions: Das Testkonto „fahrerin-02“ hat einen zweiten Faktor eingerichtet.
environment: Testumgebung mit dem Test-Mandanten des Firmenkontos.
test_data: Testkonto „fahrerin-02“, richtiges Passwort, falscher und richtiger Code.
expected_result: Mit falschem Code lehnt die App die Anmeldung ab. Mit richtigem Code zeigt sie die Liste der freien Fahrzeuge.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1636]
  verifies: [1636]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. Die Testperson meldet sich mit Passwort und falschem Code an.
2. Die Testperson meldet sich mit Passwort und richtigem Code an.
