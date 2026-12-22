---
id: 1356
type: flow
title: Keine Buchung zur Tatzeit
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/68
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/BookingGap.kt#L16
links:
  belongs_to: [1325]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
Zweigt ab in Schritt 2 des Basic Flows „Fahrer aus der Buchung ermitteln“ (FL#1355), wenn für den Caddy 3 am 09.03.2026 um 6:52 Uhr keine Buchung besteht.

1. **Lücke sehen.** Die Fuhrpark-App zeigt Petra, dass zur Tatzeit keine Buchung besteht, und nennt die Buchungen davor und danach (RQ#1449).
2. **Disposition fragen.** Petra schickt Gökhan aus dem Fall eine Rückfrage (RQ#1450).
3. **Fahrer nennen.** Gökhan antwortet mit seinem Tourplan: Dennis hatte die Frühtour, hat aber nicht gebucht.

Weiter mit Schritt 3 des Basic Flows.
