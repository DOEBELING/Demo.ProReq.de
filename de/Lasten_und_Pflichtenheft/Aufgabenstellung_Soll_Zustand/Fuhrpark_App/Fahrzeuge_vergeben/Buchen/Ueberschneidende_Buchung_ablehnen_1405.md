---
id: 1405
type: requirement
title: Überschneidende Buchung ablehnen
statement: Die Fuhrpark-App muss eine Buchung ablehnen, die sich mit einer anderen Buchung oder Reservierung desselben Fahrzeugs überschneidet.
home_topic: app-buchen
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/23
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/OverlapCheck.kt#L31
links:
  belongs_to: [1330]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
