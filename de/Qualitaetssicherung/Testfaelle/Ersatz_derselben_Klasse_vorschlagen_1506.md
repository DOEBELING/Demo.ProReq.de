---
id: 1506
type: test_case
title: Ersatz derselben Klasse vorschlagen
preconditions: „N-TE 107“ (Sprinter) ist gebucht. „N-TE 109“ (Sprinter) und „N-TE 103“ (Caddy) sind frei.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1336]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/72
---
1. **Gebuchtes Fahrzeug wählen.** dispo-01 wählt „N-TE 107“ für eine Reservierung ab 6:30 Uhr (RQ#1419).
   - Erwartet: Die App schlägt „N-TE 109“ vor und nicht „N-TE 103“.
