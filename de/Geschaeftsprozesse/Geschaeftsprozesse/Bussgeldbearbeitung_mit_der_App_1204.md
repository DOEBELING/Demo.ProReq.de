---
id: 1204
type: use_case
title: Bußgeldbearbeitung mit der App
kind: to_be
primary_actor: 1303
trigger: Ein Schreiben der Bußgeldstelle zu einem Fahrzeug des Kurierdienstes kommt an.
goal: Jedes Schreiben der Bußgeldstelle ist fristgerecht beantwortet, und niemand sucht nach Fahrer oder Beleg.
success: Die Bußgeldstelle kennt den Fahrer zur Tatzeit innerhalb der Frist, und der Beleg liegt vollständig vor.
status: specified
links:
  ordered_children: [1324, 1325, 1326, 1318]
  supporting_actor: [1301, 1304]
  replaces: [1203]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/61
---
So bearbeitet die Fuhrparkleitung einen Strafzettel mit der Fuhrpark-App. Sie ersetzt die Bußgeldbearbeitung von heute (UC#1203).

Ein Verwarnungsgeld kommt oft ohne Anhörungsbogen. Dann entfällt Schritt 6.

Das Gespräch über Tempoverstöße führt die Fuhrparkleitung unter vier Augen. Eine öffentliche Rangliste mit Namen gibt es nicht; das hat die Einigung mit Betriebsrat und Geschäftsführung festgelegt (EV#1028).
