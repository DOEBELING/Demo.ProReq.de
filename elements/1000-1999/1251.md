---
id: 1251
type: glossary_term
title: Buchung
kind: business_object
definition: Die Zusage eines Fahrzeugs an eine Fahrerin oder einen Fahrer für einen Zeitraum, als Dienstfahrt oder als Privatfahrt.
states: [angelegt, laufend, beendet, storniert]
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Eine Buchung nennt das Fahrzeug (CX#1250), die Person, Beginn und Ende und den Zweck: Dienstfahrt oder Privatfahrt. Eine Person hat zur selben Zeit höchstens eine Buchung. Aus der Buchung folgt der Fahrer zur Tatzeit eines Verstoßes (RQ#1233).

Eine Buchung ist **angelegt**, bis die Fahrerin das Fahrzeug übernimmt. Dann ist sie **laufend**. Mit der Rückgabe ist sie **beendet**. Eine angelegte Buchung kann die Fahrerin vor Beginn **stornieren**. Beendete Buchungen bewahrt der Kurierdienst so lange auf, wie die Betriebsvereinbarung es erlaubt.
