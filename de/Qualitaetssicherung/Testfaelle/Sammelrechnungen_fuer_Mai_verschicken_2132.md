---
id: 2132
type: test_case
title: Sammelrechnungen für Mai verschicken
preconditions: „kunde-01“ hat im Mai 3 zugestellte und 1 stornierten Kurierauftrag. „kunde-02“ hat im April 100 € und im Mai 250 €.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „buchhaltung-01“, „kunde-01“ und „kunde-02“; Monat Mai 2027.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2110]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
1. „buchhaltung-01“ erstellt die Sammelrechnungen für Mai 2027.
2. „buchhaltung-01“ verschickt alle Sammelrechnungen.

- Erwartet: Nach Schritt 1 hat die Rechnung von „kunde-01“ 3 Positionen. Die Rechnung von „kunde-02“ ist als auffällig markiert. Nach Schritt 2 haben beide Konten eine E-Mail, und die Finanzbuchhaltung hat zwei Rechnungen mit Kundennummer, Betrag und Fälligkeit (RQ#2115, RQ#2116, RQ#2117, RQ#2118, RQ#2119).
