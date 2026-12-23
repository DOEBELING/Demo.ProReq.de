---
id: 1500
type: test_case
title: Freies Fahrzeug sofort buchen
preconditions: Testtag 10.11.2026, 6:40 Uhr. Von 38 Fahrzeugen sind 5 frei, darunter „N-TE 107“ (interne Nummer Sprinter 7, Haken 12).
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrerin-01“ mit der Rolle Fahrerin, Führerscheinkontrolle vom 01.09.2026; Ende der Fahrt 17:00 Uhr; Zweck Dienstfahrt.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1330]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/70
---
1. Die Fahrerin öffnet die Liste der freien Fahrzeuge.
2. Die Fahrerin wählt „N-TE 107“ und gibt 17:00 Uhr als Ende an.
3. Die Fahrerin speichert die Buchung.
4. Die Fahrerin übernimmt das Fahrzeug.
5. Die Disponentin öffnet die Übersicht.

- Erwartet: Die Liste zeigt genau 5 freie Fahrzeuge. Nach dem Speichern zeigt die App Haken 12. Die Übersicht der Disposition zeigt „N-TE 107“ als gebucht bis 17:00 Uhr, Zweck Dienstfahrt, und nach der Übernahme als laufend (RQ#1400, RQ#1401, RQ#1402, RQ#1403, RQ#1404, RQ#1407).
