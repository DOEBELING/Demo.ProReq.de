---
id: 1440
type: requirement
title: Unlesbares Foto melden
statement: Wenn die Texterkennung keine Tatzeit findet oder nicht antwortet, muss die Fuhrpark-App die Fuhrparkleitung innerhalb von 10 Sekunden darauf hinweisen.
description: Der Testfall des Flows schlägt seit November 2026 fehl, weil die App bis zu 60 Sekunden auf die Texterkennung wartet (CO#1313).
home_topic: app-erfassen
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: specified
implementation:
  status: failed
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/58
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/OcrClient.kt#L77
links:
  belongs_to: [1351]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
