---
id: 1641
type: requirement
title: "Höchstens eine Stunde Datenverlust"
kind: quality
statement: "Nach dem Ausfall eines Servers muss der Betrieb die Daten des Backends mit einem Stand von höchstens einer Stunde vor dem Ausfall wiederherstellen."
description: "Szenario des Ausfalls. Ein verlorener Morgen voller Buchungen würde die Ermittlung des Fahrers zur Tatzeit unmöglich machen. Nachweis: Test der Wiederherstellung durch die IT des Kurierdienstes einmal im Jahr."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/40
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/35
---
