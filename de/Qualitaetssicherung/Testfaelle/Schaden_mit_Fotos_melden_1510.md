---
id: 1510
type: test_case
title: Schaden mit Fotos melden
preconditions: Die Fahrerin gibt „N-TE 107“ zurück.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; sechs Testfotos von je 2 MB.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1346]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/74
---
1. **Schaden melden.** fahrerin-01 meldet einen Schaden.
2. **Fotos hinzufügen.** fahrerin-01 fügt sechs Fotos hinzu (RQ#1430).
   - Erwartet: Die App nimmt fünf Fotos an und lehnt das sechste ab.
3. **Meldung senden.** fahrerin-01 sendet die Meldung (RQ#1431).
   - Erwartet: Die Fuhrparkleitung hat am selben Tag eine Nachricht mit fünf Fotos.
