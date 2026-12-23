---
id: 1525
type: test_case
title: Schutzengel wählen und zeigen
preconditions: Im März 2027 nehmen 3 Testkonten teil; eines hat 0 Verstöße, zwei haben je 1.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026 (0 Verstöße).
effectivity: "<=v2"
status: specified
links:
  belongs_to: [1375]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/80
---
1. **Kandidaten öffnen.** fuhrpark-01 öffnet die Kandidaten (RQ#1471).
   - Erwartet: Die Kandidatenliste nennt nur „fahrerin-01“.
2. **Schutzengel wählen.** fuhrpark-01 wählt „fahrerin-01“.
3. **App öffnen.** Ein zweites Testkonto öffnet die App (RQ#1472).
   - Erwartet: Alle Testkonten sehen „fahrerin-01“ als Schutzengel des Monats.
