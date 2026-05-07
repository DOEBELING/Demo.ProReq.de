---
id: 1252
type: glossary_term
title: Reservierung
kind: business_object
definition: Ein Fahrzeug, das die Disposition für eine geplante Tour im Voraus für eine bestimmte Person zurückhält.
states: [offen, übernommen, verfallen, storniert]
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
Eine Reservierung nennt das Fahrzeug (CX#1250), die Person und den Beginn. Sie ist **offen**, bis die Person das Fahrzeug übernimmt. Mit der Übernahme ist sie **übernommen** und wird zur Buchung (CX#1251). Holt niemand das Fahrzeug ab, ist sie **verfallen** (RQ#1235). Die Disposition kann eine offene Reservierung **stornieren**.
