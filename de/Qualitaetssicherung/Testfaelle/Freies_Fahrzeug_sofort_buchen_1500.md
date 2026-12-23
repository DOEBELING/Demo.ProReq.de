---
id: 1500
type: test_case
title: Freies Fahrzeug sofort buchen
preconditions: Es ist der 10.11.2026, 6:40 Uhr. Von 38 Fahrzeugen sind 5 frei, darunter „N-TE 107“ (Sprinter 7, Haken 12).
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrer:in, Führerscheinkontrolle vom 01.09.2026. Testkonto „dispo-01“ mit der Rolle Disponent:in.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1330]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. **Freie Fahrzeuge öffnen.** fahrerin-01 öffnet die Liste der freien Fahrzeuge (RQ#1400).
   - Erwartet: Die Liste zeigt genau 5 freie Fahrzeuge.
2. **Fahrzeug und Ende wählen.** fahrerin-01 wählt „N-TE 107“ und gibt 17:00 Uhr als Ende an (RQ#1401, RQ#1404).
   - Erwartet: Die App zeigt „N-TE 107“ bis 17:00 Uhr mit dem Zweck Dienstfahrt.
3. **Buchung speichern.** fahrerin-01 speichert die Buchung (RQ#1402, RQ#1403).
   - Erwartet: Die App zeigt Haken 12.
4. **Fahrzeug übernehmen.** fahrerin-01 übernimmt das Fahrzeug (RQ#1407).
   - Erwartet: Die App zeigt die Buchung als laufend.
5. **Übersicht prüfen.** dispo-01 öffnet die Übersicht.
   - Erwartet: Die Übersicht zeigt „N-TE 107“ als laufend, gebucht bis 17:00 Uhr, Zweck Dienstfahrt.
