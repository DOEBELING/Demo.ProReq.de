---
id: 1402
type: requirement
title: Freies Fahrzeug für einen Zeitraum buchen
statement: Die Fahrerin oder der Fahrer muss ein freies Fahrzeug für einen Zeitraum buchen können.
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
  - https://github.com/example-bleifuss/fuhrpark-app/pull/23
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/BookingService.kt#L48
links:
  belongs_to: [1330]
  motivated_by: [1140]
benefits:
  1140: Lena hat ihr Fahrzeug sicher, bevor jemand anderes den Schlüssel nimmt.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
