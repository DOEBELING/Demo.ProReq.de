---
id: 1365
type: flow
title: Tempoverstöße eines Monats auswerten
kind: basic
priority: 2
effectivity: ">=v2"
status: pre_approved
implementation:
  status: not_implemented
  missing: null
  evidence: []
links:
  belongs_to: [1327]
  fulfils: [1133]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/46
---
Auslöser: Am 01.04. schließt Petra den März ab.

1. **Anmelden.** Petra meldet sich mit ihrem Firmenkonto an (UC#1329).
2. **Monat wählen.** Petra wählt den Monat März (RQ#1462).
3. **Rangliste sehen.** Die Fuhrpark-App zeigt Petra die Tempoverstöße je Person mit Namen; Dennis hat vier (RQ#1463, RQ#1669). Eine öffentliche Rangliste gibt es nicht.
4. **Teamwert sehen.** Die Fuhrpark-App zeigt den anonymen Teamwert: 0,6 Tempoverstöße je Person (RQ#1465).
5. **Gespräch planen.** Petra plant ein Gespräch unter vier Augen mit Dennis. Sie kennt die Lage des Monats.

Übergreifende Anforderungen: RQ#1612.
