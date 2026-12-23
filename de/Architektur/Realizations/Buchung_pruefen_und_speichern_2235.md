---
id: 2235
type: flow
title: Buchung prüfen und speichern
kind: basic
status: draft
links:
  belongs_to: [1590]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/100
---
Auslöser: Jemand will ein freies Fahrzeug buchen.

1. **Freie Fahrzeuge abfragen.** Die Fuhrpark-App (mobil) fragt die freien Fahrzeuge beim Buchungsdienst ab (FL#1330 Schritt 2).
2. **Buchung prüfen.** Der Buchungsdienst prüft Führerscheinkontrolle und Überschneidungen (FL#1330 Schritt 6).
3. **Buchung speichern.** Der Buchungsdienst speichert die Buchung in einer Transaktion (FL#1330 Schritt 7).
4. **Haken liefern.** Der Buchungsdienst liefert der Fuhrpark-App (mobil) die Nummer des Hakens (FL#1330 Schritt 8).
5. **Übersichten aktualisieren.** Das Backend schickt den neuen Zustand des Fahrzeugs an alle offenen Übersichten (FL#1340 Schritt 4).
