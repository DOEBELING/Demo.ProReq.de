---
id: 1503
type: test_case
title: Kein Fahrzeug frei, Nachricht bei Rückgabe
preconditions: Alle 38 Fahrzeuge sind gebucht. Die Buchung von „N-TE 103“ endet als erste um 7:15 Uhr.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Rückgabe von „N-TE 103“ um 7:12 Uhr durch ein zweites Testkonto.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1332]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/71
---
1. **Freie Fahrzeuge öffnen.** fahrerin-01 öffnet die Liste der freien Fahrzeuge (RQ#1410).
   - Erwartet: Die App nennt „N-TE 103“ um 7:15 Uhr.
2. **Um Nachricht bitten.** fahrerin-01 bittet um eine Nachricht für „N-TE 103“.
3. **Fahrzeug zurückgeben.** Das zweite Testkonto gibt „N-TE 103“ um 7:12 Uhr zurück (RQ#1411).
   - Erwartet: Um 7:12 Uhr kommt beim Mock des Push-Dienstes genau eine Nachricht für „fahrerin-01“ an.
