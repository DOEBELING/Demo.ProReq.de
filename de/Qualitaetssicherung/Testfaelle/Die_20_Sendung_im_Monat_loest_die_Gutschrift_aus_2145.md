---
id: 2145
type: test_case
title: Die 20. Sendung im Monat löst die Gutschrift aus
preconditions: „kunde-01“ hat im Mai 2027 genau 19 zugestellte Sendungen, „kunde-02“ genau 20.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“, „kunde-02“ und „buchhaltung-01“; Treuebonus nach Rahmenvertrag 3 % des Monatsbetrags.
expected_result: Nach Schritt 1 gibt es zwei Sammelrechnungen. In Schritt 2 steht keine Zeile „Treuebonus“ auf der Rechnung. In Schritt 3 steht eine Zeile „Treuebonus“ mit 3 % des Monatsbetrags auf der Rechnung. In Schritt 4 zeigt die Finanzbuchhaltung genau eine Gutschrift, und zwar für „kunde-02“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2141]
  verifies: [2142, 2143]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/165
---
1. „buchhaltung-01“ erstellt und verschickt die Sammelrechnungen für Mai 2027.
2. „kunde-01“ öffnet die eigene Sammelrechnung.
3. „kunde-02“ öffnet die eigene Sammelrechnung.
4. „buchhaltung-01“ öffnet die Gutschriften in der Finanzbuchhaltung.
