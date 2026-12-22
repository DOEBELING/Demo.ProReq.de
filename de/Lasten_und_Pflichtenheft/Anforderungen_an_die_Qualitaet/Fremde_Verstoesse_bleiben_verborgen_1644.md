---
id: 1644
type: requirement
title: "Fremde Verstöße bleiben verborgen"
kind: quality
statement: "Wenn eine Fahrerin oder ein Fahrer die Schnittstelle des Backends direkt aufruft, muss das Backend die Verstöße anderer Personen verweigern."
description: "Schutzziel Vertraulichkeit; das wichtigste Qualitätsziel der Architektur. Die Betriebsvereinbarung erlaubt die namentliche Sicht nur der Fuhrparkleitung (RQ#1612). Nachweis: Sicherheitstest der Schnittstelle vor der Abnahme jeder Version."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/48
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/52
---
