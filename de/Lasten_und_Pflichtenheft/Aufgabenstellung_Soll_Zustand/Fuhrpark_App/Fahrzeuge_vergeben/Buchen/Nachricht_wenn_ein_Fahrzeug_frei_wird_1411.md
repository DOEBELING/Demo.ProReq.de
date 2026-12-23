---
id: 1411
type: requirement
title: Nachricht, wenn ein Fahrzeug frei wird
statement: Die Fuhrpark-App muss die Fahrerin oder den Fahrer auf Wunsch per Push-Nachricht benachrichtigen, sobald ein bestimmtes Fahrzeug frei ist.
home_topic: app-buchen
alternative_topics: [app-hinweise]
level: system
classification: stakeholder
kano: excitement
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/36
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/FreeVehicleNotifier.kt#L15
links:
  belongs_to: [1332]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
