---
id: 1336
type: flow
title: Wunschfahrzeug ist schon vergeben
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/33
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/SameClassSuggestion.kt#L12
links:
  belongs_to: [1321]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
Zweigt ab in Schritt 3 des Basic Flows „Fahrzeug für eine geplante Tour reservieren“ (FL#1335), wenn Dennis den Sprinter 7 schon gebucht hat.

1. **Ersatz vorschlagen.** Die Fuhrpark-App schlägt Gökhan ein freies Fahrzeug derselben Klasse vor, den Sprinter 9 (RQ#1419).
2. **Vorschlag annehmen.** Gökhan wählt den Sprinter 9.

Weiter mit Schritt 4 des Basic Flows. Geht es um eine Kundentour und eine Privatfahrt, hat die Kundentour Vorrang (RQ#1238).
