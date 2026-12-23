---
id: 1419
type: requirement
title: Fahrzeug derselben Klasse vorschlagen
statement: Wenn das gewählte Fahrzeug nicht frei ist, sollte die Fuhrpark-App ein freies Fahrzeug derselben Klasse vorschlagen.
home_topic: app-reservieren
level: software
classification: stakeholder
kano: excitement
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/33
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/SameClassSuggestion.kt#L12
links:
  belongs_to: [1336]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
