---
id: 1590
type: realization
title: 'Fahrzeug buchen: Realisierung'
status: approved
links:
  belongs_to: [1320]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/100
---
Die mobile App (ARC5#1650) fragt die freien Fahrzeuge beim Buchungsdienst (ARC5#1652) im Backend ab. Der Buchungsdienst prüft Führerscheinkontrolle und Überschneidungen und speichert die Buchung in einer Transaktion.

Nach dem Speichern liefert der Buchungsdienst die Nummer des Hakens zurück. Änderungen am Zustand eines Fahrzeugs schickt das Backend (ARC5#1651) an alle offenen Übersichten. Nachrichten an Fahrerinnen und Fahrer laufen über den Push-Dienst (CX#1602).
