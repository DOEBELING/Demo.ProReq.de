---
id: 1425
type: requirement
title: Überfälliges Fahrzeug markieren
statement: Wenn ein Fahrzeug 30 Minuten nach dem Ende der Buchung nicht zurückgegeben ist, muss die Fuhrpark-App es in der Übersicht als überfällig markieren.
home_topic: app-uebersicht
level: software
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/39
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/OverdueJob.kt#L21
links:
  belongs_to: [1341]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
