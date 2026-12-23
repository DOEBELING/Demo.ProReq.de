---
id: 1335
type: flow
title: Fahrzeug für eine geplante Tour reservieren
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/29
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/ReservationService.kt#L55
links:
  belongs_to: [1321]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
Auslöser: Um 5:50 Uhr plant Gökhan die Tour nach Erlangen. Sie startet um 6:30 Uhr, und Lena fährt sie.

1. **Anmelden.** Gökhan meldet sich mit seinem Firmenkonto an (UC#1329).
2. **Beginn wählen.** Gökhan wählt heute, 6:30 Uhr, als Beginn der Reservierung (RQ#1415).
3. **Fahrzeug wählen.** Die Fuhrpark-App zeigt die Fahrzeuge, die ab 6:30 Uhr frei sind; Gökhan wählt den Sprinter 7 (RQ#1416).
4. **Person wählen.** Gökhan reserviert den Sprinter 7 für Lena (RQ#1417).
5. **Reservierung melden.** Die Fuhrpark-App zeigt Lena die Reservierung in ihren Fahrten und schickt ihr eine Push-Nachricht (RQ#1418, RQ#1663). Der Sprinter 7 wartet auf Lena.
