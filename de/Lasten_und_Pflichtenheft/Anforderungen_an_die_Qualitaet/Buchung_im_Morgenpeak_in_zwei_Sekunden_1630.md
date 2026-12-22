---
id: 1630
type: requirement
title: "Buchung im Morgenpeak in zwei Sekunden"
kind: quality
statement: "Wenn 30 Fahrerinnen und Fahrer zwischen 6:30 und 7:00 Uhr gleichzeitig buchen, muss die Fuhrpark-App jede Buchung in höchstens zwei Sekunden bestätigen."
description: "Szenario der Nutzung. Zwischen 6:30 und 7:00 Uhr starten die meisten Touren. Gemessen wird vom Tippen auf „Buchen“ bis zur Bestätigung, im WLAN des Depots. Nachweis: Lasttest auf der Abnahmeumgebung vor jeder Abnahme."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/31
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
