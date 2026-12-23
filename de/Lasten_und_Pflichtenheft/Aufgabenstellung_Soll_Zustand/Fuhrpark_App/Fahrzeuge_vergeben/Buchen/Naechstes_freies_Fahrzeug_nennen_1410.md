---
id: 1410
type: requirement
title: Nächstes freies Fahrzeug nennen
statement: Wenn kein Fahrzeug frei ist, muss die Fuhrpark-App das Fahrzeug nennen, das als nächstes frei wird, mit Uhrzeit.
home_topic: app-buchen
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/36
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/NextFreeVehicle.kt#L27
links:
  belongs_to: [1332]
  motivated_by: [1140]
benefits:
  1140: Lena weiß, wie lange sie wartet, und kann der Disposition eine Uhrzeit nennen.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
