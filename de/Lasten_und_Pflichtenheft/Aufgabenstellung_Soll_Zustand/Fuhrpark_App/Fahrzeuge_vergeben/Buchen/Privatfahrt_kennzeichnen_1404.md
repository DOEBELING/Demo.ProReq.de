---
id: 1404
type: requirement
title: Privatfahrt kennzeichnen
statement: Die Fahrerin oder der Fahrer muss eine Buchung als Privatfahrt kennzeichnen können.
description: Der Zweck steht beim Buchen auf „Dienstfahrt“. Die Kennzeichnung entscheidet später, wer ein Bußgeld zahlt (RQ#1234).
home_topic: app-buchen
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/42
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/PurposeField.kt#L9
links:
  belongs_to: [1330]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
