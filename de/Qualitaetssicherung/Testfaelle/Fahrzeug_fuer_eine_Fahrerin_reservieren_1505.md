---
id: 1505
type: test_case
title: Fahrzeug für eine Fahrerin reservieren
preconditions: Testtag 10.11.2026, 5:50 Uhr. „N-TE 107“ ist ab 6:30 Uhr frei.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponentin; Beginn 10.11.2026, 6:30 Uhr, und als Grenzwert 11.11.2026, 6:30 Uhr; Fahrerin „fahrerin-01“.
effectivity: "<=v1 - <v2"
status: specified
links:
  belongs_to: [1335]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/72
---
1. **Folgetag wählen.** dispo-01 wählt den Beginn 11.11.2026, 6:30 Uhr (RQ#1415).
   - Erwartet: Die App bietet diesen Beginn nicht an.
2. **Selben Tag wählen.** dispo-01 wählt den Beginn 10.11.2026, 6:30 Uhr (RQ#1416).
3. **Fahrzeug und Fahrerin wählen.** dispo-01 wählt „N-TE 107“ und „fahrerin-01“ (RQ#1417).
4. **Reservierung speichern.** dispo-01 speichert die Reservierung (RQ#1418).
   - Erwartet: Die Reservierung für den 10.11. ist gespeichert, und beim Mock des Push-Dienstes kommt innerhalb einer Minute eine Nachricht für „fahrerin-01“ an.