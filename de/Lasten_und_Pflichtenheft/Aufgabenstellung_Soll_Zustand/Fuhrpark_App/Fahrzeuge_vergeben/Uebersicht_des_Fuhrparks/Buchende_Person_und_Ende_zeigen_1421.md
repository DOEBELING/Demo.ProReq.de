---
id: 1421
type: requirement
title: Buchende Person und Ende zeigen
statement: Die Disponentin oder der Disponent muss zu jedem gebuchten Fahrzeug die buchende Person und das Ende der Buchung sehen können.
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
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/fleet/VehicleDetail.kt#L33
links:
  belongs_to: [1340]
  motivated_by: [1141]
benefits:
  1141: Gökhan weiß, wen er fragen muss und wann das Fahrzeug zurück ist.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
