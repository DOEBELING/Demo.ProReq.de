---
id: 1407
type: requirement
title: Fahrzeug in der App übernehmen
statement: Die Fahrerin oder der Fahrer muss ein gebuchtes Fahrzeug bei der Abfahrt in der Fuhrpark-App übernehmen können.
description: Erst mit der Übernahme ist die Buchung laufend (CX#1251).
home_topic: app-buchen
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/25
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/BookingService.kt#L92
links:
  belongs_to: [1330]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
