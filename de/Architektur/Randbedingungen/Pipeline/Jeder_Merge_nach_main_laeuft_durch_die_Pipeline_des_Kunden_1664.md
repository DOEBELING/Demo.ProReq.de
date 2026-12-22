---
id: 1664
type: requirement
title: "Jeder Merge nach main läuft durch die Pipeline des Kunden"
kind: constraint
statement: "Jeder Merge nach main startet die Pipeline des Kurierdienstes mit Tests, statischer Sicherheitsanalyse (SAST) und Signatur."
home_topic: pipeline
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
---
Grund: Nur so ist jeder Stand in main geprüft und auslieferbar. Ein roter Schritt stoppt die Pipeline; dann geht keine Version in die Abnahmeumgebung. Die Pipeline selbst ist eine Vorgabe des Kunden (RQ#1615); welche Schritte sie hat, hat das Team festgelegt.
