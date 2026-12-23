---
id: 1443
type: requirement
title: Strafzettel von der Fahrerin oder vom Fahrer
statement: Die Fahrerin oder der Fahrer muss das Foto eines Strafzettels an die Fuhrparkleitung schicken können.
home_topic: app-erfassen
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: pre_approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/66
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/documents/DriverTicketPhoto.kt#L22
links:
  belongs_to: [1353]
  motivated_by: [1142]
benefits:
  1142: Ein Verwarnungsgeld vom Scheibenwischer erreicht Petra am selben Tag statt beim nächsten Putzen.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
---
