---
id: 1422
type: requirement
title: Namen nur für Disposition und Fuhrparkleitung
statement: Die Fuhrpark-App muss den Namen der buchenden Person nur der Disposition und der Fuhrparkleitung zeigen.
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
  - https://github.com/example-bleifuss/fuhrpark-app/pull/28
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/NameVisibility.kt#L10
links:
  belongs_to: [1340]
  motivated_by: [1144, 1147]
benefits:
  1144: Lenas Kolleginnen und Kollegen sehen nicht, wer wann wohin fährt.
  1147: Der Datenschutz kann belegen, dass nur zwei Rollen Namen sehen.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/27
---
