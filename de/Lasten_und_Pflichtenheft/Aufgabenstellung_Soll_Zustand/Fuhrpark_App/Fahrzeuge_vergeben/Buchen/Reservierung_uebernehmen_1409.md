---
id: 1409
type: requirement
title: Reservierung übernehmen
statement: Die Fahrerin oder der Fahrer muss eine eigene offene Reservierung mit einem Schritt übernehmen können.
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
  - https://github.com/example-bleifuss/fuhrpark-app/pull/31
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReservationService.kt#L101
links:
  belongs_to: [1331]
  motivated_by: [1140]
benefits:
  1140: Lena fährt los, ohne Daten noch einmal einzugeben.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
