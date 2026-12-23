---
id: 1420
type: requirement
title: Zustand jedes Fahrzeugs zeigen
statement: Die Disponentin oder der Disponent muss für jedes Fahrzeug sehen können, ob es frei, gebucht, reserviert oder gesperrt ist.
home_topic: app-uebersicht
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/27
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/fleet/FleetOverview.kt#L64
links:
  belongs_to: [1340]
  motivated_by: [1141]
benefits:
  1141: Gökhan sieht den ganzen Fuhrpark auf einen Blick, ohne herumzutelefonieren.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
