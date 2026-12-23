---
id: 1442
type: requirement
title: Folgebrief dem Fall zuordnen
statement: Wenn ein Strafzettel dasselbe Aktenzeichen wie ein bestehender Fall trägt, muss die Fuhrpark-App ihn diesem Fall zuordnen.
home_topic: app-erfassen
level: software
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/61
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/CaseMatcher.kt#L24
links:
  belongs_to: [1352]
  motivated_by: [1145]
benefits:
  1145: Sandra findet Anhörungsbogen und Bußgeldbescheid eines Verstoßes an einer Stelle.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
