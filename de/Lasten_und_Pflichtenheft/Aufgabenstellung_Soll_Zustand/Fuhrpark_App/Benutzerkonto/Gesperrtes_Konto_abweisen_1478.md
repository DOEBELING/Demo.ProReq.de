---
id: 1478
type: requirement
title: Gesperrtes Konto abweisen
statement: Wenn ein Firmenkonto gesperrt ist, muss die Fuhrpark-App die Anmeldung innerhalb von 5 Minuten nach der Sperre ablehnen.
description: Die Ablehnung nennt die Disposition als Ansprechpartnerin, damit niemand ratlos vor dem Depot steht.
home_topic: app-konto
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/17
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/auth/src/main/kotlin/AccountStatus.kt#L13
links:
  belongs_to: [1381]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/22
---
