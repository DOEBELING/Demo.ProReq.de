---
id: 1449
type: requirement
title: Buchungen um die Tatzeit zeigen
statement: Wenn zur Tatzeit keine Buchung besteht, muss die Fuhrpark-App die letzte Buchung davor und die erste danach zeigen.
home_topic: app-fahrer
level: software
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/68
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/BookingGap.kt#L16
links:
  belongs_to: [1356]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
