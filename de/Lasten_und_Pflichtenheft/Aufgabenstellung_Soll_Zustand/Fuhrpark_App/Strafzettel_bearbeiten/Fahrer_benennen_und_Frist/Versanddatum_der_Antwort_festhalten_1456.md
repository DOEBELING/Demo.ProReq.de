---
id: 1456
type: requirement
title: Versanddatum der Antwort festhalten
statement: Die Fuhrparkleitung muss das Datum festhalten können, an dem sie die Antwort an die Bußgeldstelle geschickt hat.
home_topic: app-benennen
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/74
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/HearingAnswer.kt#L88
links:
  belongs_to: [1360]
  motivated_by: [1142]
benefits:
  1142: Petra kann jederzeit belegen, dass sie fristgerecht geantwortet hat.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/31
---
