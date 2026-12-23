---
id: 2145
type: test_case
title: Die 20. Sendung im Monat löst die Gutschrift aus
preconditions: „kunde-01“ hat im Mai 2027 genau 19 zugestellte Sendungen, „kunde-02“ genau 20.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“, „kunde-02“ und „buchhaltung-01“; Treuebonus nach Rahmenvertrag 3 % des Monatsbetrags.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2141]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/165
---
1. **Rechnungen verschicken.** „buchhaltung-01“ erstellt und verschickt die Sammelrechnungen für Mai 2027.
   - Erwartet: Es gibt zwei Sammelrechnungen.
2. **Mit 19 Sendungen öffnen.** „kunde-01“ öffnet die eigene Sammelrechnung (RQ#2142).
   - Erwartet: Auf der Rechnung steht keine Zeile „Treuebonus“.
3. **Mit 20 Sendungen öffnen.** „kunde-02“ öffnet die eigene Sammelrechnung (RQ#2142).
   - Erwartet: Auf der Rechnung steht eine Zeile „Treuebonus“ mit 3 % des Monatsbetrags.
4. **Gutschriften öffnen.** „buchhaltung-01“ öffnet die Gutschriften in der Finanzbuchhaltung (RQ#2143).
   - Erwartet: Die Finanzbuchhaltung zeigt genau eine Gutschrift, und zwar für „kunde-02“.
