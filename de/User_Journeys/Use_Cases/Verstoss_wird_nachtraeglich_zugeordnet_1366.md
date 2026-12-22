---
id: 1366
type: flow
title: Verstoß wird nachträglich zugeordnet
kind: alternate
priority: 2
effectivity: "<=v2"
status: draft
implementation:
  status: not_implemented
  missing: null
  evidence: []
links:
  belongs_to: [1327]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/46
---
Zweigt ab in Schritt 3 des Basic Flows „Tempoverstöße eines Monats auswerten“ (FL#1365), wenn im April ein Anhörungsbogen zu einem Verstoß im Februar kommt.

1. **Änderung sehen.** Die Fuhrpark-App kennzeichnet den Februar als nachträglich geändert (RQ#1466).
2. **Monat neu öffnen.** Petra öffnet den Februar erneut.

Weiter mit Schritt 3 des Basic Flows, jetzt für den Februar.
