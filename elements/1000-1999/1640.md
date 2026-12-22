---
id: 1640
type: requirement
title: "Backend nach Ausfall in vier Stunden zurück"
kind: quality
statement: "Nach dem Ausfall eines Servers muss der Betrieb das Backend in höchstens vier Stunden wieder bereitstellen."
description: "Szenario des Ausfalls. Bis dahin sehen Fahrerinnen und Fahrer ihre eigenen Buchungen ohne Netz (RQ#1633). Nachweis: Test der Wiederherstellung durch die IT des Kurierdienstes einmal im Jahr."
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
