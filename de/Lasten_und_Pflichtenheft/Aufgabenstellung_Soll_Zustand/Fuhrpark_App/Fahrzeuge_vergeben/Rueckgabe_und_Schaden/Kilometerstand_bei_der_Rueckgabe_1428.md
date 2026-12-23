---
id: 1428
type: requirement
title: Kilometerstand bei der Rückgabe
statement: Die Fuhrpark-App muss bei der Rückgabe einen Kilometerstand verlangen, der nicht kleiner ist als der letzte.
home_topic: app-rueckgabe
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/35
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/Odometer.kt#L17
links:
  belongs_to: [1345]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
