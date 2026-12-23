---
id: 1509
type: test_case
title: Fahrzeug zurückgeben
preconditions: Die Fahrerin hat eine laufende Buchung von „N-TE 107“. Der letzte Kilometerstand ist 48.000.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Kilometerstände 47.999 und 48.213.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1345]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/74
---
1. **Buchung beenden.** fahrerin-01 beendet die Buchung (RQ#1427).
2. **Zu kleinen Stand eingeben.** fahrerin-01 gibt 47.999 ein (RQ#1428).
   - Erwartet: Die App lehnt 47.999 ab.
3. **Richtigen Stand eingeben.** fahrerin-01 gibt 48.213 ein und bestätigt den Tankstand (RQ#1429).
   - Erwartet: Die App nimmt 48.213 an. „N-TE 107“ ist nach höchstens 10 Sekunden in der Übersicht frei.
