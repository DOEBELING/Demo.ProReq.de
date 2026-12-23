---
id: 1345
type: flow
title: Fahrzeug nach der Tour zurückgeben
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/35
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/ReturnScreen.kt#L30
links:
  belongs_to: [1323]
  fulfils: [1131]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
Auslöser: Lena ist um 16:50 Uhr zurück im Depot und parkt den Sprinter 7.

1. **Rückgabe starten.** Lena beendet in der Fuhrpark-App ihre Buchung des Sprinter 7 (RQ#1427, RQ#1634, RQ#1672).
2. **Kilometerstand eingeben.** Lena gibt den Kilometerstand 48.213 ein (RQ#1428).
3. **Tankstand prüfen.** Lena bestätigt, dass mehr als ein Viertel Diesel im Tank ist (RQ#1239).
4. **Fahrzeug freigeben.** Die Fuhrpark-App gibt den Sprinter 7 für neue Buchungen frei (RQ#1429).
5. **Schlüssel aufhängen.** Lena hängt den Schlüssel an den Haken 12. Die Fahrt ist beendet, und der Sprinter 7 ist frei.
