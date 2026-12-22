---
id: 1667
type: requirement
title: "Automatische Tests nur mit erfundenen Daten"
kind: constraint
statement: "Automatische Tests und Lasttests nutzen nur erfundene Personen, Kennzeichen und Strafzettel."
home_topic: test
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/41
---
Grund: Echte Bescheide sind Personendaten (RQ#1611). Die erfundenen Daten liegen als Datei im Repository und werden bei jedem Aufbau der Umgebung neu geladen. Echte Strafzettel kommen nur nach der Arbeitsvereinbarung zum Umgang mit Fahrerdaten auf die Testumgebung (RQ#1047), etwa zur Erprobung der Texterkennung.
