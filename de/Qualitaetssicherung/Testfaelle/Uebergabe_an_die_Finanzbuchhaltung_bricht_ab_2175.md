---
id: 2175
type: test_case
title: Übergabe an die Finanzbuchhaltung bricht ab
preconditions: Drei Sammelrechnungen für Mai 2027 sind erstellt. Der Mock der Finanzbuchhaltung nimmt die ersten beiden an und lehnt die dritte ab, weil die Kundennummer fehlt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „buchhaltung-01“; Rechnungen „R-501“, „R-502“ und „R-503“.
expected_result: In Schritt 1 zeigt das Kundenportal „R-503“ mit dem Grund „Kundennummer fehlt“. Nach Schritt 3 hat der Mock jede der drei Rechnungen genau einmal.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2110]
  verifies: [2169, 2170]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. „buchhaltung-01“ verschickt alle drei Sammelrechnungen.
2. „buchhaltung-01“ ergänzt die Kundennummer.
3. „buchhaltung-01“ wiederholt die Übergabe.
