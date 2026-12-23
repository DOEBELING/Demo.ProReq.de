---
id: 1413
type: requirement
title: Fahrzeug ohne Schlüssel sperren
statement: Wenn ein Schlüssel als fehlend gemeldet ist, muss die Fuhrpark-App das Fahrzeug für neue Buchungen sperren.
home_topic: app-schluessel
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/44
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/VehicleLock.kt#L20
links:
  belongs_to: [1333]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
