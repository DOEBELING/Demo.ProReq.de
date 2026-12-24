---
id: 2240
type: test_case
title: Fahrzeug für die Frühtour am nächsten Tag reservieren
preconditions: Testtag 13.04.2027, 17:00 Uhr. „N-TE 107“ ist am 14.04.2027 ab 5:30 Uhr frei.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „dispo-01“ mit der Rolle Disponent; Beginn 14.04.2027, 5:30 Uhr, und als Grenzwert 15.04.2027, 5:30 Uhr; Fahrer „fahrer-02“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2239]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/170
---
1. **Übernächsten Tag wählen.** dispo-01 wählt den Beginn 15.04.2027, 5:30 Uhr (RQ#2238).
   - Erwartet: Die App bietet diesen Beginn nicht an.
2. **Nächsten Tag wählen.** dispo-01 wählt den Beginn 14.04.2027, 5:30 Uhr (RQ#2238, RQ#1416).
   - Erwartet: Die App zeigt „N-TE 107“ als frei.
3. **Fahrzeug und Fahrer wählen.** dispo-01 wählt „N-TE 107“ und „fahrer-02“ (RQ#1417).
4. **Reservierung speichern.** dispo-01 speichert die Reservierung (RQ#1418).
   - Erwartet: Die Reservierung für den 14.04.2027, 5:30 Uhr, ist gespeichert, und beim Mock des Push-Dienstes kommt innerhalb einer Minute eine Nachricht für „fahrer-02“ an.