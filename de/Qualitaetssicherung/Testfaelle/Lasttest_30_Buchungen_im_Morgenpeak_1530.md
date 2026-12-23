---
id: 1530
type: test_case
title: 'Lasttest: 30 Buchungen im Morgenpeak'
preconditions: Testtag 10.11.2026. 38 Testfahrzeuge, davon 30 frei. Keine andere Last auf der Abnahmeumgebung.
environment: Abnahmeumgebung in Größe der Produktion, Mocks für Firmenkonto und Push-Dienst (RQ#1668).
test_data: 30 erfundene Testkonten „fahrerin-01“ bis „fahrerin-30“, je ein freies Fahrzeug.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1630]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. **Testkonten anmelden.** Das Lastwerkzeug meldet 30 Testkonten innerhalb einer Minute an.
2. **Gleichzeitig buchen.** Jedes Testkonto bucht ein anderes freies Fahrzeug.
   - Erwartet: Keine Buchung schlägt fehl.
3. **Zeit messen.** Das Lastwerkzeug misst die Zeit vom Tippen bis zur Bestätigung (RQ#1630).
   - Erwartet: Jede der 30 Buchungen ist in höchstens zwei Sekunden bestätigt.
