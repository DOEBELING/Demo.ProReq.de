---
id: 1346
type: flow
title: Schaden bei der Rückgabe melden
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/47
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/DamageReport.kt#L15
links:
  belongs_to: [1323]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
Zweigt ab in Schritt 2 des Basic Flows „Fahrzeug nach der Tour zurückgeben“ (FL#1345), wenn Lena einen Kratzer an der Hecktür sieht.

1. **Schaden beschreiben.** Lena meldet einen Kratzer an der Hecktür und fügt zwei Fotos hinzu (RQ#1430, RQ#1662).
2. **Fuhrparkleitung informieren.** Die Fuhrpark-App schickt die Meldung an Petra (RQ#1431).

Weiter mit Schritt 3 des Basic Flows.
