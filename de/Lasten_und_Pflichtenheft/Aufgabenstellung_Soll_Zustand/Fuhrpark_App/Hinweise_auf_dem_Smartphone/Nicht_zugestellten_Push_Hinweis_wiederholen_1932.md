---
id: 1932
type: requirement
title: Nicht zugestellten Push-Hinweis wiederholen
statement: Die App muss einen Push-Hinweis, den der Push-Dienst nicht zustellen kann, nach fünf Minuten erneut senden, höchstens dreimal.
home_topic: app-hinweise
level: system
classification: stakeholder
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1333]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/151
---
Schnittstelle zum Push-Dienst (CX#1602). Nach dem dritten Versuch erscheint der Hinweis in der Übersicht der Disposition (RQ#1414).
