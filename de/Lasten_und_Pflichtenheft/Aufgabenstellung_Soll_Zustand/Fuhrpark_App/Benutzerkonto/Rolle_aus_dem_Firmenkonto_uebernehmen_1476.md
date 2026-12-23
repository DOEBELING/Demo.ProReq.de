---
id: 1476
type: requirement
title: Rolle aus dem Firmenkonto übernehmen
statement: Die Fuhrpark-App muss die Rolle einer Person bei jeder Anmeldung aus dem Firmenkonto übernehmen.
home_topic: app-konto
level: software
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/14
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/auth/src/main/kotlin/RoleMapping.kt#L22
links:
  belongs_to: [1380]
  motivated_by: [1146]
benefits:
  1146: Felix pflegt Rollen nur an einer Stelle, im Verzeichnisdienst.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/22
---
