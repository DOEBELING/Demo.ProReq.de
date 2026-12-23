---
id: 1426
type: requirement
title: Buchung durch die Disposition verlängern
statement: Die Disponentin oder der Disponent muss das Ende einer laufenden Buchung verschieben können.
home_topic: app-uebersicht
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/39
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/BookingService.kt#L130
links:
  belongs_to: [1341]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
