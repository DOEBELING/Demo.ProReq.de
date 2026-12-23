---
id: 1457
type: requirement
title: Fall an die Buchhaltung geben
statement: Wenn die Fuhrparkleitung eine Antwort an die Bußgeldstelle festhält, muss die Fuhrpark-App die Buchhaltung mit dem Beleg benachrichtigen.
home_topic: app-bussgeld
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/75
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/AccountingNotifier.kt#L16
links:
  belongs_to: [1360]
  motivated_by: [1145]
benefits:
  1145: Sandra bekommt Betrag und Beleg zusammen und muss nicht nachfragen.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/31
---
