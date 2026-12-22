---
id: 1238
type: rule
title: Eine Kundentour geht vor
kind: business_rule
subkind: behavioral
statement: Wenn eine Kundentour und eine Privatfahrt dasselbe Fahrzeug zur selben Zeit brauchen, muss die Kundentour Vorrang haben.
description: Verhaltensregel. Die Disposition löst den Konflikt und sagt der Fahrerin der Privatfahrt Bescheid. Ändern darf die Regel die Disposition.
level: system
status: pre_approved
process_steps:
  1202: [2]
links:
  governs: [1251]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
