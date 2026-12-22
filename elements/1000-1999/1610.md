---
id: 1610
type: requirement
title: "Daten im EU-Rechenzentrum in Nürnberg"
kind: constraint
statement: "Die Fuhrpark-App muss alle personenbezogenen Daten im Rechenzentrum des Kurierdienstes in Nürnberg speichern."
description: "Vorgabe der Geschäftsführung und der IT des Kurierdienstes. Folge für die Architektur: kein Cloud-Dienst für Datenbank und Dateiablage; das Backend läuft auf der Plattform des Kunden (ARC9#1682). Einzige Ausnahme ist der Texterkennungsdienst in der EU, der Fotos nur kurz verarbeitet (ARC9#1681)."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/9
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/35
---
