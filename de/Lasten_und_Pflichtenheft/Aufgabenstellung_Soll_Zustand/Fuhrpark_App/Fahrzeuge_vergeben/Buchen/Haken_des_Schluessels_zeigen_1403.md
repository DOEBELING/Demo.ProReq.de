---
id: 1403
type: requirement
title: Haken des Schlüssels zeigen
statement: Wenn eine Buchung gespeichert ist, muss die Fuhrpark-App den Haken am Schlüsselbrett zeigen, an dem der Schlüssel des Fahrzeugs hängt.
home_topic: app-buchen
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/25
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/KeyHook.kt#L12
links:
  belongs_to: [1330]
  motivated_by: [1140]
benefits:
  1140: Lena greift direkt zum richtigen Schlüssel und sucht nicht am ganzen Brett.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
