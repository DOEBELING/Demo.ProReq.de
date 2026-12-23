---
id: 1351
type: flow
title: Foto ist nicht lesbar
kind: alternate
priority: 1
effectivity: "<=v1"
status: specified
implementation:
  status: failed
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/58
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/OcrClient.kt#L77
links:
  belongs_to: [1324]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
Zweigt ab in Schritt 3 des Basic Flows „Anhörungsbogen fotografieren und erfassen“ (FL#1350), wenn die Texterkennung im Foto keine Tatzeit findet oder nicht antwortet.

1. **Fehler melden.** Die Fuhrpark-App sagt Petra nach höchstens 10 Sekunden, dass sie das Foto nicht lesen kann, und zeigt leere Felder (RQ#1440, RQ#1927).
2. **Angaben eintippen.** Petra tippt Kennzeichen, Tatzeit, Tatort und Art des Verstoßes von Hand ein (RQ#1441).

Weiter mit Schritt 5 des Basic Flows.
