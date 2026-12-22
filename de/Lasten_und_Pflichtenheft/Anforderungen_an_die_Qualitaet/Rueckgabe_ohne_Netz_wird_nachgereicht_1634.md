---
id: 1634
type: requirement
title: "Rückgabe ohne Netz wird nachgereicht"
kind: quality
statement: "Wenn das Netz nach einer Rückgabe ohne Netz zurückkommt, muss die Fuhrpark-App die Rückgabe innerhalb einer Minute an das Backend übertragen."
description: "Szenario des Ausfalls. Ohne diese Regel stünde ein zurückgegebenes Fahrzeug für die Disposition noch als gebucht in der Übersicht. Nachweis: Test im Flugmodus auf beiden Plattformen."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/44
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
