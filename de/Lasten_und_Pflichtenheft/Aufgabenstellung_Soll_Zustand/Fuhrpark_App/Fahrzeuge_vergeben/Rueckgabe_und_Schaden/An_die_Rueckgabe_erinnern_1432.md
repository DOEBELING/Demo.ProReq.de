---
id: 1432
type: requirement
title: An die Rückgabe erinnern
statement: Wenn eine Buchung seit 15 Minuten abgelaufen ist, muss die Fuhrpark-App die Fahrerin oder den Fahrer per Push-Nachricht an die Rückgabe erinnern.
home_topic: app-rueckgabe
alternative_topics: [app-hinweise]
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/49
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReturnReminder.kt#L19
links:
  belongs_to: [1347]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
