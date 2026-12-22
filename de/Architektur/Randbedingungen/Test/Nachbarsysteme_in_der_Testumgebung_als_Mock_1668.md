---
id: 1668
type: requirement
title: "Nachbarsysteme in der Testumgebung als Mock"
kind: constraint
statement: "Auf der Testumgebung ersetzt je ein Mock den Texterkennungsdienst, das Firmenkonto und den Push-Dienst."
home_topic: test
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
---
Grund: Tests sollen nicht von fremden Diensten abhängen. Die Abnahmeumgebung nutzt dagegen die echten Dienste, damit Unterschiede vor der Produktion auffallen (CO#1706).
