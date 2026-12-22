---
id: 1381
type: flow
title: Firmenkonto ist gesperrt
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/17
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/auth/src/main/kotlin/AccountStatus.kt#L13
links:
  belongs_to: [1329]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/22
---
Zweigt ab in Schritt 2 des Basic Flows „Mit dem Firmenkonto anmelden“ (FL#1380), wenn das Konto einer Aushilfe nach dem Ende ihres Vertrags gesperrt ist.

1. **Anmeldung ablehnen.** Die Fuhrpark-App lehnt die Anmeldung ab und nennt die Disposition als Ansprechpartnerin (RQ#1478).

Der Use Case endet ohne Anmeldung.
