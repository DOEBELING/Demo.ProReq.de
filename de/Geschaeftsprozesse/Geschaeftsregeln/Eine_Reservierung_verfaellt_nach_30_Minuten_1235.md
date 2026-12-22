---
id: 1235
type: rule
title: Eine Reservierung verfällt nach 30 Minuten
kind: business_rule
subkind: behavioral
statement: Wenn niemand das Fahrzeug 30 Minuten nach Beginn der Reservierung übernommen hat, muss die Reservierung verfallen.
description: Verhaltensregel. So bleibt kein reserviertes Fahrzeug ungenutzt auf dem Hof stehen. Ändern darf die Regel die Disposition, im Einvernehmen mit der Fuhrparkleitung.
level: system
status: approved
process_steps:
  1202: [4]
links:
  governs: [1252]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
