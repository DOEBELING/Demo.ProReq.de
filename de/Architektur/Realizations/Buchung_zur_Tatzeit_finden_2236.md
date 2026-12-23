---
id: 2236
type: flow
title: Buchung zur Tatzeit finden
kind: basic
status: draft
links:
  belongs_to: [1592]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/102
---
Auslöser: Die Fuhrparkleitung hat einen Fall geöffnet (FL#1355 Schritt 1).

1. **Buchung anfragen.** Der Belegdienst fragt den Buchungsdienst nach der Buchung zu Kennzeichen und Tatzeit (FL#1355 Schritt 2).
2. **Person nennen.** Der Buchungsdienst ordnet die Buchung einer Person zu und nennt sie dem Belegdienst.
3. **Nachricht senden.** Das Backend schickt nach der Zuordnung durch die Fuhrparkleitung eine Nachricht ohne Namen und Kennzeichen über den Push-Dienst der Mobilplattformen (FL#1355 Schritt 4, RQ#1663).
4. **Antwort speichern.** Der Belegdienst speichert die Antwort der Person am Fall (FL#1355 Schritt 5).
