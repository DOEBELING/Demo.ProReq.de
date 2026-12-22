---
id: 2101
type: glossary_term
title: Sammelrechnung
kind: business_object
definition: Die Rechnung über alle zugestellten Kurieraufträge eines Geschäftskunden in einem Kalendermonat.
states: [erstellt, versendet, beanstandet, freigegeben]
status: draft
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
Eine Sammelrechnung hat eine Position je Kurierauftrag (CX#2048). Jede Position nennt Datum, Strecke, Kostenstelle, Festpreis und Zuschläge.

Sie ist **erstellt**, bis die Buchhaltung sie verschickt. Dann ist sie **versendet**. Hat der Geschäftskunde eine Frage zu einer Position, ist sie **beanstandet**. Sie ist **freigegeben**, sobald der Geschäftskunde sie bestätigt.
