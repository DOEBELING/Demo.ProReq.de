---
id: 1531
type: test_case
title: Zweiter Faktor bei der Anmeldung
preconditions: Das Testkonto „fahrerin-02“ hat einen zweiten Faktor eingerichtet.
environment: Testumgebung mit dem Test-Mandanten des Firmenkontos.
test_data: Testkonto „fahrerin-02“, richtiges Passwort, falscher und richtiger Code.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1636]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. **Falschen Code eingeben.** fahrerin-02 meldet sich mit Passwort und falschem Code an (RQ#1636).
   - Erwartet: Die App lehnt die Anmeldung ab.
2. **Richtigen Code eingeben.** fahrerin-02 meldet sich mit Passwort und richtigem Code an (RQ#1636).
   - Erwartet: Die App zeigt die Liste der freien Fahrzeuge.
