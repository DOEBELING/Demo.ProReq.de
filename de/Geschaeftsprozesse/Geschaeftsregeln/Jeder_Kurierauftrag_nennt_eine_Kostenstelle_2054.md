---
id: 2054
type: rule
title: Jeder Kurierauftrag nennt eine Kostenstelle
kind: business_rule
subkind: behavioral
statement: Der Geschäftskunde muss zu jedem Kurierauftrag eine Kostenstelle angeben.
description: Verhaltensregel. Eine fehlende Kostenstelle ist der häufigste Grund für eine Rückfrage zur Sammelrechnung (CO#2039). Ändern darf die Regel die Buchhaltung.
level: system
status: draft
links:
  governs: [2048]
process_steps:
  2055: [2]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
