---
id: 1450
type: requirement
title: Rückfrage an die Disposition
statement: Die Fuhrparkleitung muss aus einem Fall eine Rückfrage an die Disposition schicken können.
home_topic: app-fahrer
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/68
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/DispatchQuestion.kt#L23
links:
  belongs_to: [1356]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
