---
id: 1431
type: requirement
title: Schadensmeldung an die Fuhrparkleitung
statement: Wenn ein Schaden gemeldet ist, muss die Fuhrpark-App die Fuhrparkleitung am selben Tag benachrichtigen.
home_topic: app-rueckgabe
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/47
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/DamageNotifier.kt#L11
links:
  belongs_to: [1346]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
