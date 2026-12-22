---
id: 2133
type: test_case
title: Sammelrechnung mit Zuschlag freigeben
preconditions: Die Sammelrechnung für Mai hat 3 Positionen auf 2 Kostenstellen. Eine Position hat einen Zuschlag für 14 Minuten Wartezeit.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“ und „buchhaltung-01“; Kostenstellen „Zahnersatz“ und „Prothetik“.
expected_result: In Schritt 1 stehen zu jeder Position Datum, Strecke, Kostenstelle und Preis da. Am Zuschlag steht „14 Minuten Wartezeit“. Die Rechnung zeigt zwei Summen. In Schritt 3 stehen „kunde-01“ und die Uhrzeit der Freigabe da.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2111]
  verifies: [2120, 2121, 2122, 2123, 2124]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
1. „kunde-01“ öffnet die Sammelrechnung für Mai.
2. „kunde-01“ gibt die Sammelrechnung frei.
3. „buchhaltung-01“ öffnet dieselbe Sammelrechnung.
