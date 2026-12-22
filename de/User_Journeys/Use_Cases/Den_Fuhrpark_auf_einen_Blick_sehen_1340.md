---
id: 1340
type: flow
title: Den Fuhrpark auf einen Blick sehen
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/27
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/fleet/FleetOverview.kt#L64
links:
  belongs_to: [1322]
  fulfils: [1131]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/26
---
Auslöser: Um 7:05 Uhr ruft ein Kunde an und braucht eine Eiltour nach Fürth.

1. **Anmelden.** Gökhan meldet sich mit seinem Firmenkonto an (UC#1329).
2. **Übersicht öffnen.** Die Fuhrpark-App zeigt Gökhan alle 38 Fahrzeuge mit Kennzeichen und Zustand: frei, gebucht, reserviert oder gesperrt (RQ#1420, RQ#1631, RQ#1923).
3. **Fahrzeug prüfen.** Gökhan sieht beim Sprinter 7, dass Lena ihn bis 17:00 Uhr gebucht hat (RQ#1421, RQ#1422, RQ#1924).
4. **Neue Buchung sehen.** Bucht jemand ein Fahrzeug, zeigt die Fuhrpark-App die Änderung in der offenen Übersicht (RQ#1423).
5. **Auslastung ansehen.** Gökhan sieht in der Übersicht auch, wie oft jede Fahrzeugklasse in den letzten 30 Tagen gebucht war (RQ#1424).
6. **Tour planen.** Gökhan plant die Eiltour mit dem freien Caddy 3. Er musste dafür niemanden anrufen.
