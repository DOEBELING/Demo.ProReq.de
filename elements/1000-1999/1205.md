---
id: 1205
type: use_case
title: Führerscheinkontrolle
kind: as_is
trigger: Das Halbjahr beginnt im Januar oder Juli, oder eine neue Fahrerin fängt an.
success: Für jede Fahrerin und jeden Fahrer liegt eine Kontrolle vor, die höchstens 6 Monate alt ist.
status: pre_approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/34
---
Der Halter muss prüfen, ob die Fahrer seiner Fahrzeuge eine gültige Fahrerlaubnis haben. Beim Kurierdienst Bleifuß läuft das so:

1. Die Fuhrparkleiterin hängt im Depot einen Aushang mit den Terminen der Kontrolle auf.
2. Die Fahrerin zeigt ihren Führerschein im Büro der Fuhrparkleitung vor.
3. Die Fuhrparkleiterin prüft Klasse, Gültigkeit und Auflagen des Führerscheins.
4. Die Fuhrparkleiterin trägt Datum und Ergebnis in die Kontrollliste ein.
5. Die Fuhrparkleiterin erinnert alle, die nach zwei Wochen noch fehlen.
6. Die Fuhrparkleiterin gibt die Liste der kontrollierten Fahrer an die Disposition.

Die Regeln dazu: Die Kontrolle findet spätestens alle 6 Monate statt (RQ#1232). Ohne gültige Kontrolle bucht niemand ein Fahrzeug (RQ#1231).

**Schwachstellen**

- **Schritt 4:** Die Kontrollliste ist aus Papier. Die Disposition sieht sie nicht.
- **Schritt 6:** Die Liste kommt bei der Disposition oft erst Wochen später an. Bis dahin vergibt die Disposition Fahrzeuge ohne Prüfung.

Einen eigenen Soll-Prozess gibt es noch nicht. Die Fuhrpark-App übernimmt seit v1 nur das Datum der letzten Kontrolle und sperrt die Buchung danach. Ob die Kontrolle selbst in die App wandert, ist offen (CO#1291).
