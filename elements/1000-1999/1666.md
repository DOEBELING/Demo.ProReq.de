---
id: 1666
type: requirement
title: "Funktionen von v2 hinter einem Feature-Flag"
kind: constraint
statement: "Code für eine Funktion von v2 liegt hinter einem Feature-Flag, das in Produktion ausgeschaltet bleibt, bis v2 abgenommen ist."
home_topic: feature-flags
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/63
---
Grund: Das Team baut v2 auf demselben Zweig main wie die Wartung von v1. So kann jede Version von v1 ausgeliefert werden, ohne dass die Monatsauswertung vor der Einführung sichtbar wird. Ein Flag wird zwei Wochen nach dem Go-live von v2 mit seinem alten Code entfernt.
