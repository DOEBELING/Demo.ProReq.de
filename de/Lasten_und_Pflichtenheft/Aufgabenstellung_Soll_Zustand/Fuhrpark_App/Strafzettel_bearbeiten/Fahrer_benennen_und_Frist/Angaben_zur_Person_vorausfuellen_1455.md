---
id: 1455
type: requirement
title: Angaben zur Person vorausfüllen
statement: Die Fuhrpark-App muss die Angaben zur Fahrerin oder zum Fahrer für die Antwort an die Bußgeldstelle aus den Stammdaten vorausfüllen.
home_topic: app-benennen
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/74
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/HearingAnswer.kt#L51
links:
  belongs_to: [1360]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/31
---
