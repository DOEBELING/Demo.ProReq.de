---
id: 1361
type: flow
title: Verstoß auf einer Privatfahrt
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/79
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/PayrollExport.kt#L40
links:
  belongs_to: [1326]
  fulfils: [1135]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
Zweigt ab in Schritt 6 des Basic Flows „Fahrer fristgerecht benennen“ (FL#1360), wenn Dennis den Sprinter 7 für seinen Umzug am Samstag als Privatfahrt gebucht hatte.

1. **Privatfahrt erkennen.** Die Fuhrpark-App zeigt beim Fall, dass die Buchung zur Tatzeit eine Privatfahrt war (RQ#1458).
2. **Abzug bereitstellen.** Die Fuhrpark-App stellt das Bußgeld als Abzug für die Lohnbuchhaltung bereit (RQ#1459, RQ#1234, RQ#1933).
3. **Abzug buchen.** Sandra übernimmt den Abzug in die Lohnbuchhaltung.

Der Use Case endet; Dennis zahlt das Bußgeld selbst.
