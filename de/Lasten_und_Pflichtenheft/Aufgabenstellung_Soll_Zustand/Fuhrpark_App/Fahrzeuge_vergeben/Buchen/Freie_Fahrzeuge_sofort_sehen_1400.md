---
id: 1400
type: requirement
title: Freie Fahrzeuge sofort sehen
statement: Die Fahrerin oder der Fahrer muss alle Fahrzeuge sehen können, die zum aktuellen Zeitpunkt frei sind.
home_topic: app-buchen
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/23
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/FreeVehicleList.kt#L21
links:
  belongs_to: [1330]
  motivated_by: [1140]
benefits:
  1140: Lena sieht in Sekunden, welcher Transporter frei ist, statt am Schlüsselbrett zu suchen.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
