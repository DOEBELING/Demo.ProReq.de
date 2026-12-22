---
id: 1811
type: ai_rule
title: Personen in Anforderungen nur mit ihrer Rolle
statement: Anforderungen, Regeln und Testfälle nennen Menschen nur mit ihrer Rolle, z. B. „die Fuhrparkleitung“, nie mit einem Namen.
effectivity: "<=v1"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/4
---
Eine Anforderung gilt für alle, die eine Rolle haben, auch für die, die später kommen. Ein Name macht sie zur Regel für eine einzelne Person und bindet sie an eine Besetzung, die sich ändert.

Erlaubte Rollen sind die Akteure des Use-Case-Modells: Fahrerin oder Fahrer (PE#1301), Disponentin oder Disponent (PE#1302), Fuhrparkleitung (PE#1303) und Buchhaltung (PE#1304).

Namen bleiben dort, wo sie hingehören: Ein Flow erzählt eine Geschichte mit einer benannten Person, z. B. Lena Hofmann, und konkreten Daten (DPR#104). Wer im Projekt wer ist, steht auf der Seite „Menschen und Rollen“.

In einem Projekt über Tempoverstöße hat die Regel einen zweiten Grund: Keine Anforderung und kein Testfall darf den Eindruck erwecken, eine bestimmte Person habe viele Verstöße. Testdaten nutzen deshalb erfundene Personen, nie die Beteiligten des Projekts.
