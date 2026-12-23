---
id: 1705
type: occurrence
title: Ohne Verzeichnisdienst meldet sich am Morgen niemand an
kind: risk
status: treated
probability: 2
impact: 3
category: technical
links:
  affects: [1601, 1684]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
Die Anmeldung hängt am Verzeichnisdienst des Kurierdienstes (CX#1601). Fällt er zwischen 6 und 7 Uhr aus, kann sich niemand neu anmelden und buchen.

**Wenn nichts geschieht:** Die Touren starten zu spät, wie früher bei der Suche nach Schlüsseln.

**Vorgeschlagene Maßnahmen:** Eine Sitzung hält 14 Stunden (RQ#1637), also meldet sich am Morgen nur an, wer am Vortag nicht gefahren ist. Für den Notfall vergibt die Disposition die Fahrzeuge wie früher am Schlüsselbrett und trägt die Buchungen danach nach. Die IT des Kurierdienstes überwacht den Verzeichnisdienst ab 5 Uhr.

**Stand:** behandelt. Alle drei Maßnahmen gelten seit dem Go-live am 5. Oktober 2026.
