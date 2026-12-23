---
id: 1408
type: requirement
title: Eigene Reservierung zuerst zeigen
statement: Wenn die Fahrerin oder der Fahrer für heute eine Reservierung hat, muss die Fuhrpark-App diese Reservierung vor den freien Fahrzeugen zeigen.
home_topic: app-buchen
level: software
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/31
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/ReservationCard.kt#L18
links:
  belongs_to: [1331]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
