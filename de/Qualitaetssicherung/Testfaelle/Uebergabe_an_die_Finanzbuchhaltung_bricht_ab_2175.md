---
id: 2175
type: test_case
title: Übergabe an die Finanzbuchhaltung bricht ab
preconditions: Drei Sammelrechnungen für Mai 2027 sind erstellt. Der Mock der Finanzbuchhaltung nimmt die ersten beiden an und lehnt die dritte ab, weil die Kundennummer fehlt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „buchhaltung-01“; Rechnungen „R-501“, „R-502“ und „R-503“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2110]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. **Sammelrechnungen verschicken.** „buchhaltung-01“ verschickt alle drei Sammelrechnungen (RQ#2170).
   - Erwartet: Das Kundenportal zeigt „R-503“ mit dem Grund „Kundennummer fehlt“.
2. **Kundennummer ergänzen.** „buchhaltung-01“ ergänzt die Kundennummer.
3. **Übergabe wiederholen.** „buchhaltung-01“ wiederholt die Übergabe (RQ#2169).
   - Erwartet: Der Mock hat jede der drei Rechnungen genau einmal.
