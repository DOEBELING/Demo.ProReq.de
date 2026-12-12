---
id: 1201
type: use_case
title: Fahrzeugvergabe heute
kind: as_is
trigger: Eine Fahrerin oder ein Fahrer braucht für die nächste Tour ein Fahrzeug.
success: Die Fahrerin fährt mit einem Fahrzeug los, und die Excel-Liste nennt sie meistens als Nutzerin.
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/18
---
So läuft die Vergabe vor der Fuhrpark-App. Die Fuhrpark-App ändert diesen Ablauf in der Fahrzeugvergabe mit der App (UC#1202).

1. Die Fahrerin ruft die Disposition an und fragt nach einem freien Fahrzeug.
2. Der Disponent sucht in der Datei `Fuhrpark_FINAL_v7.xlsx` ein freies Fahrzeug.
3. Der Disponent sagt der Fahrerin ein Fahrzeug zu.
4. Der Disponent trägt den Namen der Fahrerin in die Excel-Liste ein.
5. Die Fahrerin holt den Schlüssel am Schlüsselbrett im Depot.
6. Die Fahrerin sucht das Fahrzeug auf dem Hof.
7. Die Fahrerin fährt die Tour.
8. Die Fahrerin hängt den Schlüssel an das Schlüsselbrett zurück.
9. Der Disponent trägt die Rückgabe in die Excel-Liste ein.

**Schwachstellen**

- **Schritt 1:** In der Frühschicht zwischen 6:00 und 7:30 Uhr klingelt das Telefon der Disposition etwa 25-mal. Jeder Anruf kostet zwei bis drei Minuten.
- **Schritt 2:** Die Excel-Liste ist oft nicht aktuell. Ein Fahrzeug gilt als frei, obwohl jemand es gerade fährt.
- **Schritt 3:** Niemand prüft hier, ob der Führerschein der Fahrerin kontrolliert ist (RQ#1231).
- **Schritt 5:** Etwa zweimal pro Woche fehlt ein Schlüssel. Die Suche dauert dann 15 bis 30 Minuten.
- **Schritt 9:** Die Rückgabe fehlt in etwa jedem fünften Fall in der Liste. Genau diese Lücken machen später die Suche nach dem Fahrer zur Tatzeit schwer (UC#1203).

Aus diesem Ablauf entstehen zwei Geschäftsbedarfe: Fahrzeuge stehen, während andere suchen (CO#1211), und die Buchungsdaten zeigen den wahren Bedarf an Fahrzeugen (CO#1213).
