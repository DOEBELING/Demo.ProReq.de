---
id: 1613
type: requirement
title: "Läuft unter iOS ab Version 17"
kind: constraint
statement: "Die Fuhrpark-App muss auf verwalteten Smartphones mit iOS ab Version 17 laufen."
description: "Die IT des Kurierdienstes verwaltet auch die eigenen iPhones mit einem Arbeitsprofil und lässt keine ältere Version zu. Folge für die Architektur: Eine Funktion, die erst ab iOS 18 verfügbar ist, braucht in der App einen Ersatz für iOS 17."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/12
links:
  assumes: [1621]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
