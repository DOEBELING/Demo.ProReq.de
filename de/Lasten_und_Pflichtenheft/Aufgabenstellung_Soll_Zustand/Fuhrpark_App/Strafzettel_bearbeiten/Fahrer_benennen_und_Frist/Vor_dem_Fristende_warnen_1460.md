---
id: 1460
type: requirement
title: Vor dem Fristende warnen
statement: Wenn ein Fall drei Arbeitstage vor dem Ende der Antwortfrist noch offen ist, muss die Fuhrpark-App die Fuhrparkleitung per Push-Nachricht warnen.
home_topic: app-benennen
alternative_topics: [app-hinweise]
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/76
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/DeadlineJob.kt#L18
links:
  belongs_to: [1362]
  motivated_by: [1142, 1143]
  fulfils: [1210]
benefits:
  1142: Petra verpasst keine Frist mehr, auch nicht im Urlaub der Vertretung.
  1143: Der Kurierdienst entgeht einer Fahrtenbuchauflage und ihren Kosten.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/31
---
