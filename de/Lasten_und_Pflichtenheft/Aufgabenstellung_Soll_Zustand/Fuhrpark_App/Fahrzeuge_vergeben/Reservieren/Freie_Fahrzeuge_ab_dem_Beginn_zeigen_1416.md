---
id: 1416
type: requirement
title: Freie Fahrzeuge ab dem Beginn zeigen
statement: Die Fuhrpark-App muss beim Reservieren die Fahrzeuge zeigen, die ab dem gewählten Beginn frei sind.
home_topic: app-reservieren
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/29
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/Availability.kt#L40
links:
  belongs_to: [1335]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
