---
id: 1201
type: use_case
title: Fahrzeugvergabe per Telefon und Excel
kind: as_is
trigger: Eine Fahrerin oder ein Fahrer braucht für die nächste Tour ein Fahrzeug.
success: Die Fahrerin fährt mit einem Fahrzeug los, und die Excel-Liste nennt sie meistens als Nutzerin.
status: specified
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/18
---
So läuft die Vergabe vor der Fuhrpark-App. Die Fuhrpark-App ändert diesen Ablauf in der Fahrzeugvergabe mit der App (UC#1202).

**Schwachstellen**

- **Schritt 1:** In der Frühschicht zwischen 6:00 und 7:30 Uhr klingelt das Telefon der Disposition etwa 25-mal. Jeder Anruf kostet zwei bis drei Minuten.
- **Schritt 2:** Die Excel-Liste ist oft nicht aktuell. Ein Fahrzeug gilt als frei, obwohl jemand es gerade fährt.
- **Schritt 3:** Niemand prüft hier, ob der Führerschein der Fahrerin kontrolliert ist (RQ#1231).
- **Schritt 5:** Etwa zweimal pro Woche fehlt ein Schlüssel. Die Suche dauert dann 15 bis 30 Minuten.
- **Schritt 9:** Die Rückgabe fehlt in etwa jedem fünften Fall in der Liste. Genau diese Lücken machen später die Suche nach dem Fahrer zur Tatzeit schwer (UC#1203).

Aus diesem Ablauf entstehen zwei Geschäftsbedarfe: Fahrzeuge stehen, während andere suchen (CO#1211), und die Buchungsdaten zeigen den wahren Bedarf an Fahrzeugen (CO#1213).
