---
id: 1231
type: rule
title: Nur mit kontrolliertem Führerschein buchen
kind: business_rule
subkind: behavioral
statement: Wer ein Fahrzeug bucht, muss eine Führerscheinkontrolle haben, die höchstens 6 Monate alt ist.
description: Verhaltensregel. Der Halter haftet, wenn er ein Fahrzeug an jemanden ohne gültige Fahrerlaubnis gibt. Die Kontrolle selbst regelt die Führerscheinkontrolle (UC#1205). Ändern darf die Regel die Geschäftsführung.
level: system
status: approved
process_steps:
  1202: [2]
links:
  governs: [1251]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/34
---
