---
id: 1592
type: realization
title: 'Fahrer zur Tatzeit ermitteln: Realisierung'
status: pre_approved
links:
  belongs_to: [1325]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/102
---
Der Belegdienst (ARC5#1653) fragt den Buchungsdienst (ARC5#1652) nach der Buchung zu Kennzeichen und Tatzeit. Der Buchungsdienst ist der einzige Baustein, der eine Buchung einer Person zuordnet.

Ordnet die Fuhrparkleitung den Fall zu, schickt das Backend (ARC5#1651) eine Nachricht ohne Namen und Kennzeichen über den Push-Dienst (CX#1602). Die Antwort der Fahrerin oder des Fahrers speichert der Belegdienst am Fall.
