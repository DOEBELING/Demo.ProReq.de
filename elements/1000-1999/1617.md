---
id: 1617
type: requirement
title: "Anmeldung nur mit dem Firmenkonto"
kind: constraint
statement: "Die Fuhrpark-App muss jede Person über ihr Firmenkonto anmelden."
description: "Vorgabe aus der Richtlinie zur Informationssicherheit des Kurierdienstes. Folge für die Architektur: Die App kennt keine eigenen Passwörter; sie nutzt den Verzeichnisdienst des Kurierdienstes (CX#1601) über OpenID Connect (ARC9#1684)."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/15
links:
  assumes: [1622]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
