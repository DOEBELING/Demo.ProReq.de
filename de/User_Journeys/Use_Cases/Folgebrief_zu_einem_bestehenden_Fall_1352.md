---
id: 1352
type: flow
title: Folgebrief zu einem bestehenden Fall
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/61
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/CaseMatcher.kt#L24
links:
  belongs_to: [1324]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
Zweigt ab in Schritt 4 des Basic Flows „Anhörungsbogen fotografieren und erfassen“ (FL#1350), wenn am 28.04.2026 der Bußgeldbescheid zum Verstoß vom 03.03.2026 kommt.

1. **Fall erkennen.** Die Fuhrpark-App erkennt am Aktenzeichen, dass es den Fall schon gibt (RQ#1442).
2. **Brief anhängen.** Petra hängt den Bußgeldbescheid als zweiten Beleg an den Fall (RQ#1237).

Der Use Case endet; der Fall hat jetzt beide Schreiben.
