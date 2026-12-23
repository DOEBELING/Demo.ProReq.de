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
1. **Sammelrechnungen erstellen.** „buchhaltung-01“ erstellt die Sammelrechnungen für Mai 2027 (RQ#2115, RQ#2116).
   - Erwartet: Die Rechnung von „kunde-01“ hat 3 Positionen. Die Rechnung von „kunde-02“ ist als auffällig markiert.
2. **Sammelrechnungen verschicken.** „buchhaltung-01“ verschickt alle Sammelrechnungen (RQ#2117, RQ#2118, RQ#2119).
   - Erwartet: Beide Konten haben eine E-Mail, und die Finanzbuchhaltung hat zwei Rechnungen mit Kundennummer, Betrag und Fälligkeit.
