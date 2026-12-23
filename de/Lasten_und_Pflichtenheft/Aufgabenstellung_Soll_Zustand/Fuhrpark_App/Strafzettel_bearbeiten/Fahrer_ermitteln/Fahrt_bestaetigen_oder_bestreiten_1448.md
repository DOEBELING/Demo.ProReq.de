---
id: 1448
type: requirement
title: Fahrt bestätigen oder bestreiten
statement: Die Fahrerin oder der Fahrer muss auf einen zugeordneten Fall mit „Ich bin gefahren“ oder „Ich bin nicht gefahren“ antworten können.
home_topic: app-fahrer
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/64
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/documents/CaseAnswer.kt#L28
links:
  belongs_to: [1355]
  motivated_by: [1144]
benefits:
  1144: Dennis kann sich äußern, bevor sein Name an die Behörde geht.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
