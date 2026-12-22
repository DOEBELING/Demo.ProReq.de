---
id: 1953
type: requirement
title: Neue Bibliotheken nur mit passender Lizenz
kind: constraint
statement: "Jede neue Bibliothek braucht eine Lizenz, die den Einsatz im Kurierdienst erlaubt, und steht danach in der Lock-Datei."
home_topic: abhaengigkeiten
level: software
classification: stakeholder
effectivity: <=v1
status: specified
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/155
---
Grund: Der Kurierdienst haftet für die Lizenzen der Software, die in seinem Betrieb läuft (RQ#1615). Die Pipeline prüft die Lizenzen bei jedem Merge.
