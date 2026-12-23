---
id: 1423
type: requirement
title: Übersicht ohne Neuladen aktuell
statement: Die Fuhrpark-App muss eine neue Buchung innerhalb von 10 Sekunden in jeder offenen Übersicht zeigen.
home_topic: app-uebersicht
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/27
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/fleet/LiveUpdates.kt#L19
links:
  belongs_to: [1340]
  motivated_by: [1141]
benefits:
  1141: Gökhan plant nie mit einem Fahrzeug, das gerade weg ist.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
