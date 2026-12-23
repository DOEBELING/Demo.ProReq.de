---
id: 1418
type: requirement
title: Reservierung melden
statement: Wenn die Disposition eine Reservierung speichert, muss die Fuhrpark-App die Fahrerin oder den Fahrer innerhalb von einer Minute per Push-Nachricht informieren.
home_topic: app-reservieren
alternative_topics: [app-hinweise]
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/30
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReservationNotifier.kt#L14
links:
  belongs_to: [1335]
  motivated_by: [1140]
benefits:
  1140: Lena weiß schon auf dem Weg ins Depot, welches Fahrzeug auf sie wartet.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
