---
id: 1439
type: requirement
title: Foto als Beleg speichern
statement: Die Fuhrpark-App muss das Foto eines Strafzettels mit unverändertem Bildinhalt und ohne EXIF-Daten als Beleg zum Fall speichern.
home_topic: app-erfassen
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: specified
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/52
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/EvidenceStore.kt#L22
links:
  belongs_to: [1350]
  motivated_by: [1145]
benefits:
  1145: Sandra findet zu jedem Betrag das Schreiben der Behörde.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
