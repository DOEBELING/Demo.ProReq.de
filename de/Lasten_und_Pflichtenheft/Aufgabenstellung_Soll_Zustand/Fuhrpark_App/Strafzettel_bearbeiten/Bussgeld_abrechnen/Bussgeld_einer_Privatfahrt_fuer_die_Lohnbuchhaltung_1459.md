---
id: 1459
type: requirement
title: Bußgeld einer Privatfahrt für die Lohnbuchhaltung
statement: Wenn ein Verstoß auf einer Privatfahrt geschah, muss die Fuhrpark-App das Bußgeld als Abzug für die Lohnbuchhaltung bereitstellen.
home_topic: app-bussgeld
level: system
classification: stakeholder
kano: basic
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/79
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/PayrollExport.kt#L40
links:
  belongs_to: [1361]
  motivated_by: [1143]
benefits:
  1143: Der Kurierdienst zahlt kein Bußgeld, das auf einer Privatfahrt entstand.
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
