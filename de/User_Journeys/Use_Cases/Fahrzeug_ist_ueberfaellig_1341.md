---
id: 1341
type: flow
title: Fahrzeug ist überfällig
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/39
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/OverdueJob.kt#L21
links:
  belongs_to: [1322]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
Zweigt ab in Schritt 2 des Basic Flows „Den Fuhrpark auf einen Blick sehen“ (FL#1340), wenn Lenas Buchung um 17:00 Uhr endete und der Sprinter 7 um 17:30 Uhr noch fehlt.

1. **Überfälliges sehen.** Die Fuhrpark-App markiert den Sprinter 7 in der Übersicht als überfällig (RQ#1425).
2. **Fahrerin anrufen.** Gökhan ruft Lena an. Sie steht im Stau auf der A73.
3. **Buchung verlängern.** Gökhan verlängert Lenas Buchung bis 18:30 Uhr (RQ#1426, RQ#1230).

Der Use Case endet; der Sprinter 7 ist bis 18:30 Uhr verplant.
