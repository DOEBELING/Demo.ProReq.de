---
id: 1436
type: requirement
title: Angaben aus dem Foto erkennen
statement: Die Fuhrpark-App sollte Kennzeichen, Tatzeit, Tatort und Art des Verstoßes aus dem Foto eines Strafzettels erkennen.
description: Die Texterkennung übernimmt ein externer Dienst in der EU (CX#1604).
home_topic: app-erfassen
level: system
classification: stakeholder
kano: excitement
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/55
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/OcrClient.kt#L31
links:
  belongs_to: [1350]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
