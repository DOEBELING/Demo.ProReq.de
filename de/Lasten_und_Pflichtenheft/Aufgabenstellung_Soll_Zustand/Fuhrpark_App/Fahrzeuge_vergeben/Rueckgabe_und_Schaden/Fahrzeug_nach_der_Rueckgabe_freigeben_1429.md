---
id: 1429
type: requirement
title: Fahrzeug nach der Rückgabe freigeben
statement: Wenn die Fahrerin oder der Fahrer eine Buchung beendet, muss die Fuhrpark-App das Fahrzeug innerhalb von 10 Sekunden für neue Buchungen freigeben.
home_topic: app-rueckgabe
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/35
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/BookingService.kt#L151
links:
  belongs_to: [1345]
  motivated_by: [1140]
benefits:
  1140: Die nächste Fahrerin bekommt das Fahrzeug, sobald Lena es abgestellt hat.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/28
---
