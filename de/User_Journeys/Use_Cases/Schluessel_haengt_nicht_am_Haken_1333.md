---
id: 1333
type: flow
title: Schlüssel hängt nicht am Haken
kind: alternate
priority: 1
effectivity: "<=v1"
status: specified
implementation:
  status: partly_implemented
  missing: Die Push-Nachricht an die Disposition fehlt noch. Gökhan sieht die Meldung erst, wenn er die Übersicht neu lädt.
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/44
links:
  belongs_to: [1320]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Zweigt ab in Schritt 9 des Basic Flows „Ein freies Fahrzeug sofort buchen“ (FL#1330), wenn am genannten Haken kein Schlüssel hängt.

1. **Fehlen melden.** Lena meldet in der Fuhrpark-App, dass der Schlüssel des gebuchten Fahrzeugs fehlt (RQ#1412).
2. **Fahrzeug sperren.** Die Fuhrpark-App beendet Lenas Buchung und sperrt das Fahrzeug, bis der Schlüssel wieder da ist (RQ#1413).
3. **Disposition informieren.** Die Fuhrpark-App schickt Gökhan sofort über den Push-Dienst der Mobilplattformen eine Nachricht mit Fahrzeug und Uhrzeit (RQ#1414, RQ#1932, RQ#1663).

Weiter mit Schritt 2 des Basic Flows; Lena wählt ein anderes freies Fahrzeug.
