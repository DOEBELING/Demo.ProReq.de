---
id: 1636
type: requirement
title: "Anmeldung mit zweitem Faktor"
kind: quality
statement: "Die Fuhrpark-App muss bei jeder Anmeldung einen zweiten Faktor des Firmenkontos verlangen."
description: "Schutzziel Vertraulichkeit: Buchungen und Strafzettel sind Personendaten. Der zweite Faktor kommt aus dem Firmenkonto (CX#1601); die App fragt ihn nicht selbst ab. Nachweis: Test der Anmeldung ohne zweiten Faktor auf der Abnahmeumgebung."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/15
links: {assumes: [1622]}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
