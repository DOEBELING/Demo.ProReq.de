---
id: 1355
type: flow
title: Fahrer aus der Buchung ermitteln
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/63
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/DriverAtOffence.kt#L33
links:
  belongs_to: [1325]
  fulfils: [1132, 1134]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
Auslöser: Der Fall „N-BF 412, 03.03.2026, 14:37 Uhr“ ist erfasst. Petra will wissen, wer gefahren ist.

1. **Fall öffnen.** Petra öffnet den Fall in der Fuhrpark-App (RQ#1639).
2. **Buchung finden.** Die Fuhrpark-App findet die Buchung, in der die Tatzeit liegt: Dennis hatte den Sprinter 7 von 7:10 bis 15:45 Uhr (RQ#1445, RQ#1233).
3. **Fahrer zuordnen.** Petra ordnet den Fall Dennis zu (RQ#1446).
4. **Fahrer informieren.** Die Fuhrpark-App teilt Dennis per Push-Nachricht mit, dass ein Verstoß auf ihn wartet (RQ#1447, RQ#1663).
5. **Fahrt bestätigen.** Dennis bestätigt in der App, dass er gefahren ist (RQ#1448). Petra kennt den Fahrer zur Tatzeit.
