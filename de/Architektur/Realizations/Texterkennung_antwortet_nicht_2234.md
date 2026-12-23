---
id: 2234
type: flow
title: Texterkennung antwortet nicht
kind: alternate
status: draft
links:
  belongs_to: [1591]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/101
---
Zweigt ab in Schritt 5 des Basic Flows „Angaben automatisch auslesen“ (FL#2233), wenn der Texterkennungsdienst keine Antwort schickt.

1. **Ausfall melden.** Der Belegdienst meldet der Fuhrpark-App (mobil) nach höchstens 10 Sekunden, dass keine Angaben vorliegen (FL#1351 Schritt 1).
2. **Eingabefelder zeigen.** Die Fuhrpark-App (mobil) zeigt leere Felder für die Eingabe von Hand (FL#1351 Schritt 2).

Weiter mit Schritt 7 des Basic Flows.
