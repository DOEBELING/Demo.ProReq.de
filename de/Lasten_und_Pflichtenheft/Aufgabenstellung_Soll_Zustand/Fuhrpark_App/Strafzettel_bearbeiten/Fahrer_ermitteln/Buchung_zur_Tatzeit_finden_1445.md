---
id: 1445
type: requirement
title: Buchung zur Tatzeit finden
statement: Die Fuhrpark-App muss zu Kennzeichen und Tatzeit eines Falls die Buchung finden, in der die Tatzeit liegt.
home_topic: app-fahrer
level: system
classification: stakeholder
kano: excitement
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/63
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/DriverAtOffence.kt#L33
links:
  belongs_to: [1355]
  motivated_by: [1142]
  fulfils: [1132]
benefits:
  1142: Petra findet den Fahrer zur Tatzeit in Sekunden statt nach Tagen mit Excel und Telefon.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
