---
id: 1507
type: test_case
title: Fuhrpark-Übersicht mit Namen nur für berechtigte Rollen
preconditions: Von 38 Fahrzeugen sind 20 gebucht, 5 reserviert, 1 gesperrt und 12 frei.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin; Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; eine neue Buchung um 7:05 Uhr.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1340]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/73
---
1. **Übersicht öffnen.** dispo-01 öffnet die Übersicht (RQ#1420).
   - Erwartet: dispo-01 sieht 38 Fahrzeuge mit Zustand.
2. **Gebuchtes Fahrzeug öffnen.** dispo-01 öffnet „N-TE 107“ (RQ#1421).
   - Erwartet: dispo-01 sieht die buchende Person und 17:00 Uhr.
3. **Neue Buchung abwarten.** Ein zweites Testkonto bucht „N-TE 103“; dispo-01 misst die Zeit bis zur Anzeige (RQ#1423).
   - Erwartet: Die neue Buchung erscheint in höchstens 10 Sekunden.
4. **Als Fahrerin öffnen.** fahrerin-01 öffnet „N-TE 107“ (RQ#1422).
   - Erwartet: fahrerin-01 sieht die Zustände, aber keine Namen.
