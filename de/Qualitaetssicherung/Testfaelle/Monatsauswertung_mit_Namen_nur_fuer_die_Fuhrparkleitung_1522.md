---
id: 1522
type: test_case
title: Monatsauswertung mit Namen nur für die Fuhrparkleitung
preconditions: Im März 2027 gibt es 10 Testkonten mit der Rolle Fahrerin oder Fahrer und 6 bestätigte Tempoverstöße; „fahrer-02“ hat 4.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026.
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1365]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/79
---
1. **Monat wählen.** fuhrpark-01 wählt März 2027 (RQ#1462, RQ#1465).
   - Erwartet: fuhrpark-01 sieht „fahrer-02“ mit 4 Verstößen oben und den Teamwert 0,6.
2. **Als Fahrerin öffnen.** fahrerin-01 versucht, die Monatsauswertung zu öffnen (RQ#1463).
   - Erwartet: fahrerin-01 sieht keine Rangliste.
