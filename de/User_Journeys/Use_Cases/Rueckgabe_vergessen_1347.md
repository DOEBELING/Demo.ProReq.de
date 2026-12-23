---
id: 1347
type: flow
title: Rückgabe vergessen
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/49
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReturnReminder.kt#L19
links:
  belongs_to: [1323]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
Zweigt ab vor Schritt 1 des Basic Flows „Fahrzeug nach der Tour zurückgeben“ (FL#1345), wenn Lena um 17:05 Uhr den Schlüssel aufhängt, die Buchung aber nicht beendet.

1. **Erinnerung erhalten.** Um 17:15 Uhr erinnert die Fuhrpark-App Lena mit einer Push-Nachricht an die Rückgabe (RQ#1432, RQ#1663).
2. **Rückgabe nachholen.** Lena öffnet die Nachricht und beendet ihre Buchung.

Weiter mit Schritt 2 des Basic Flows.
