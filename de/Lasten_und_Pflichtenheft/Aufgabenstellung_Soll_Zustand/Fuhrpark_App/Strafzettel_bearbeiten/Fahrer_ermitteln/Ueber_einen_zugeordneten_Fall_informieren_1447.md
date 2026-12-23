---
id: 1447
type: requirement
title: Über einen zugeordneten Fall informieren
statement: Wenn die Fuhrparkleitung einen Fall zuordnet, muss die Fuhrpark-App die Fahrerin oder den Fahrer innerhalb von 5 Minuten benachrichtigen.
home_topic: app-fahrer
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
  - https://github.com/example-bleifuss/fuhrpark-app/pull/64
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/CaseNotifier.kt#L12
links:
  belongs_to: [1355]
  motivated_by: [1144]
benefits:
  1144: Dennis erfährt vom Verstoß zuerst selbst, nicht über den Flurfunk.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
