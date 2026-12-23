---
id: 1417
type: requirement
title: Für eine Fahrerin oder einen Fahrer reservieren
statement: Die Disponentin oder der Disponent muss eine Reservierung einer bestimmten Fahrerin oder einem bestimmten Fahrer zuordnen können.
home_topic: app-reservieren
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/29
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReservationService.kt#L73
links:
  belongs_to: [1335]
  motivated_by: [1141]
benefits:
  1141: Gökhan sieht sofort, für wen ein Fahrzeug bereitsteht.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
