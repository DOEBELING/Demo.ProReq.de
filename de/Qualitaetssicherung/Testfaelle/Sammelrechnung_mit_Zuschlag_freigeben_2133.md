---
id: 2133
type: test_case
title: Sammelrechnung mit Zuschlag freigeben
preconditions: Die Sammelrechnung für Mai hat 3 Positionen auf 2 Kostenstellen. Eine Position hat einen Zuschlag für 14 Minuten Wartezeit.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“ und „buchhaltung-01“; Kostenstellen „Zahnersatz“ und „Prothetik“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2111]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
1. **Sammelrechnung öffnen.** „kunde-01“ öffnet die Sammelrechnung für Mai (RQ#2120, RQ#2121, RQ#2122).
   - Erwartet: Zu jeder Position stehen Datum, Strecke, Kostenstelle und Preis da. Am Zuschlag steht „14 Minuten Wartezeit“. Die Rechnung zeigt zwei Summen.
2. **Sammelrechnung freigeben.** „kunde-01“ gibt die Sammelrechnung frei (RQ#2123).
3. **Freigabe ansehen.** „buchhaltung-01“ öffnet dieselbe Sammelrechnung (RQ#2124).
   - Erwartet: „kunde-01“ und die Uhrzeit der Freigabe stehen da.
