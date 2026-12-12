---
id: 1700
type: occurrence
title: Konflikte nach Rückgaben ohne Netz löst nur eine einfache Regel
kind: risk
status: accepted
probability: 2
impact: 2
category: technical
technical_debt: true
links:
  affects: [1685, 1652]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
Der Buchungsdienst übernimmt Aktionen aus der Warteschlange einer App in der Reihenfolge ihres Eintreffens. Kommt eine Rückgabe erst nach der nächsten Buchung desselben Fahrzeugs an, zeigt die Übersicht kurz einen falschen Stand. Die Ermittlung des Fahrers zur Tatzeit kann dann eine falsche Zeit nutzen.

**Wenn nichts geschieht:** Etwa zweimal im Monat muss die Disposition einen Stand von Hand korrigieren. Bei einem Strafzettel in dieser Zeit prüft die Fuhrparkleitung den Fahrer von Hand.

**Maßnahme:** In v2 bekommt jede Aktion die Uhrzeit des Geräts, und der Buchungsdienst sortiert danach. Aufwand etwa drei Tage.

**Entscheidung:** Jonas Ebert (PE#1102) und Petra Wendel (PE#1106) nehmen die Schuld für v1 bewusst in Kauf. Der Fall ist selten, und der Go-live am 5. Oktober 2026 war wichtiger. Die Maßnahme ist für v2 geplant.
