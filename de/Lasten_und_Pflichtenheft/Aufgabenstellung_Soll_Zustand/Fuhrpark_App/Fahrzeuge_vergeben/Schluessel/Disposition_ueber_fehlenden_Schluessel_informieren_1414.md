---
id: 1414
type: requirement
title: Disposition über fehlenden Schlüssel informieren
statement: Wenn ein Schlüssel als fehlend gemeldet ist, muss die Fuhrpark-App die Disposition innerhalb von einer Minute per Push-Nachricht informieren.
home_topic: app-schluessel
level: system
classification: stakeholder
kano: performance
effectivity: "<=v1"
status: approved
implementation:
  status: partly_implemented
  missing: Die Push-Nachricht an die Disposition fehlt noch. Die Meldung erscheint erst, wenn die Übersicht neu geladen wird.
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/44
links:
  belongs_to: [1333]
  motivated_by: [1141]
benefits:
  1141: Gökhan erfährt vom fehlenden Schlüssel, ohne dass Lena ihn anrufen muss.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
