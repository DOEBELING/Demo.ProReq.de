---
id: 1451
type: requirement
title: Begründung beim Bestreiten
statement: Wenn die Fahrerin oder der Fahrer einen Fall bestreitet, muss die Fuhrpark-App eine Begründung von mindestens 10 Zeichen verlangen.
home_topic: app-fahrer
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/71
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/Objection.kt#L29
links:
  belongs_to: [1357]
  motivated_by: [1144]
benefits:
  1144: Dennis' Einwand steht schwarz auf weiß neben der Buchung und geht nicht verloren.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
