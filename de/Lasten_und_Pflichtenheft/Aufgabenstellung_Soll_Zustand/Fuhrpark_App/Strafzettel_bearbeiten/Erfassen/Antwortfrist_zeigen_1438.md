---
id: 1438
type: requirement
title: Antwortfrist zeigen
statement: Die Fuhrpark-App muss zu jedem offenen Fall das Ende der Frist für die Antwort an die Bußgeldstelle zeigen.
home_topic: app-erfassen
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/57
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/Deadline.kt#L14
links:
  belongs_to: [1350]
  motivated_by: [1142]
benefits:
  1142: Petra sieht jeden Tag, welcher Brief zuerst dran ist.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
