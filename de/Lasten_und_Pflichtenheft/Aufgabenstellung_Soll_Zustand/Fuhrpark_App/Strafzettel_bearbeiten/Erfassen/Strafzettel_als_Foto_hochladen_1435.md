---
id: 1435
type: requirement
title: Strafzettel als Foto hochladen
statement: Die Fuhrparkleitung muss einen Strafzettel als Foto oder PDF hochladen können.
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
  - https://github.com/example-bleifuss/fuhrpark-app/pull/52
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/TicketUpload.kt#L38
links:
  belongs_to: [1350]
  motivated_by: [1142]
benefits:
  1142: Petra erfasst den Brief am Tag des Eingangs, bevor er im Stapel verschwindet.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
