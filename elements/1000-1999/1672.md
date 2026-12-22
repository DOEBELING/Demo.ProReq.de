---
id: 1672
type: requirement
title: "Offline-Aktionen in Reihenfolge nachreichen"
kind: constraint
statement: "Die App speichert Aktionen ohne Netz in einer lokalen Warteschlange und überträgt sie in der Reihenfolge ihrer Entstehung."
home_topic: offline
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {follows_from: [1685]}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
Grund: Das folgt aus der Entscheidung für eine lokale Warteschlange (ARC9#1685). Eine Rückgabe darf nicht vor ihrer Buchung im Backend ankommen.
