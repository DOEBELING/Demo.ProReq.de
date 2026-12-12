---
id: 1204
type: use_case
title: Bußgeldbearbeitung mit der App
kind: to_be
trigger: Ein Schreiben der Bußgeldstelle zu einem Fahrzeug des Kurierdienstes kommt an.
success: Die Bußgeldstelle kennt den Fahrer zur Tatzeit innerhalb der Frist, und der Beleg liegt vollständig vor.
status: approved
links:
  ordered_children: [1324, 1325, 1326, 1318]
  replaces: [1203]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/61
---
So bearbeitet die Fuhrparkleitung einen Strafzettel mit der Fuhrpark-App. Sie ersetzt die Bußgeldbearbeitung von heute (UC#1203).

1. Die Buchhaltung gibt den Brief am Tag des Eingangs an die Fuhrparkleitung.
2. Die Fuhrparkleiterin fotografiert das Schreiben und lädt es als Beleg hoch.
3. Die Fuhrparkleiterin prüft Kennzeichen und Tatzeit des Verstoßes.
4. Die Fuhrparkleiterin ermittelt den Fahrer zur Tatzeit aus der Buchung.
5. Die Fuhrparkleiterin informiert den Fahrer über den Verstoß.
6. Die Fuhrparkleiterin benennt den Fahrer der Bußgeldstelle.
7. Die Buchhaltung bucht das Verwarnungsgeld oder Bußgeld mit dem Beleg.

Ein Verwarnungsgeld kommt oft ohne Anhörungsbogen. Dann entfällt Schritt 6.

**Regeln der Schritte**

- **Schritt 2:** Zu jedem Verstoß gehört ein Beleg (RQ#1237).
- **Schritt 4:** Fahrer zur Tatzeit ist, wer zur Tatzeit eine Buchung des Fahrzeugs hatte (RQ#1233).
- **Schritt 6:** Die Fuhrparkleitung benennt den Fahrer innerhalb von 5 Arbeitstagen (RQ#1236).
- **Schritt 7:** Das Bußgeld einer Privatfahrt zahlt der Fahrer selbst (RQ#1234).

Das Gespräch über Tempoverstöße führt die Fuhrparkleitung unter vier Augen. Eine öffentliche Rangliste mit Namen gibt es nicht; das hat die Einigung mit Betriebsrat und Geschäftsführung festgelegt (EV#1028).
