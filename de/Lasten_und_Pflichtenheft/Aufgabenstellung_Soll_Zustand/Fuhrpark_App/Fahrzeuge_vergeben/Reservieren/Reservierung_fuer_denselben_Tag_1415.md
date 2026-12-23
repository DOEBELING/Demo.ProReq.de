---
id: 1415
type: requirement
title: Reservierung für denselben Tag
statement: Die Disponentin oder der Disponent muss ein Fahrzeug für einen Beginn am selben Tag reservieren können.
description: Eine Reservierung über Nacht ist offen (CO#1062).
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
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReservationService.kt#L55
links:
  belongs_to: [1335]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
