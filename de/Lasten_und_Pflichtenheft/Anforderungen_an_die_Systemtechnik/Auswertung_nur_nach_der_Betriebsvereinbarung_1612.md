---
id: 1612
type: requirement
title: Auswertung nur nach der Betriebsvereinbarung
kind: constraint
statement: Die Fuhrpark-App muss Tempoverstöße nur so auswerten, wie es die Betriebsvereinbarung „Fuhrpark-App“ erlaubt.
description: 'Die technische Auswertung von Verhalten braucht die Mitbestimmung des Betriebsrats (§ 87 Abs. 1 Nr. 6 BetrVG). Geschäftsführung und Betriebsrat haben sich am 9. April 2026 geeinigt (EV#1028); die Betriebsvereinbarung ist seit Juli 2026 unterschrieben (EV#1012). Die Vereinbarung erlaubt die namentliche Auswertung nur der Fuhrparkleitung; jede Fahrerin und jeder Fahrer sieht nur die eigenen Werte und den anonymen Teamwert. Folge für die Architektur: Der Auswertungsdienst arbeitet mit Pseudonymen (ARC9#1683).'
level: system
classification: stakeholder
effectivity: "<=v2"
status: approved
implementation:
  status: not_implemented
  missing: null
  evidence: []
links:
  fulfils: [1911]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/52
---
