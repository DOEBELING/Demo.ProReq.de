---
id: 1331
type: flow
title: Reserviertes Fahrzeug übernehmen
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/31
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/ReservationCard.kt#L18
links:
  belongs_to: [1320]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
Zweigt ab in Schritt 2 des Basic Flows „Ein freies Fahrzeug sofort buchen“ (FL#1330), wenn Gökhan für Lena schon ein Fahrzeug reserviert hat.

1. **Reservierung sehen.** Die Fuhrpark-App zeigt Lena ihre Reservierung des Sprinter 7 ab 6:30 Uhr vor allen freien Fahrzeugen (RQ#1408).
2. **Reservierung übernehmen.** Lena übernimmt die Reservierung um 6:45 Uhr, also innerhalb der 30 Minuten nach ihrem Beginn (RQ#1409, RQ#1235).

Weiter mit Schritt 8 des Basic Flows.
