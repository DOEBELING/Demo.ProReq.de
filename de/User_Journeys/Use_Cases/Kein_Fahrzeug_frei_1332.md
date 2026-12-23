---
id: 1332
type: flow
title: Kein Fahrzeug frei
kind: alternate
priority: 1
effectivity: "<=v1"
status: specified
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/36
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/NextFreeVehicle.kt#L27
links:
  belongs_to: [1320]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Zweigt ab in Schritt 2 des Basic Flows „Ein freies Fahrzeug sofort buchen“ (FL#1330), wenn um 6:40 Uhr alle 38 Fahrzeuge gebucht oder reserviert sind.

1. **Engpass sehen.** Die Fuhrpark-App zeigt Lena, dass kein Fahrzeug frei ist, und nennt das nächste freie: den Caddy 3 um 7:15 Uhr (RQ#1410).
2. **Hinweis bestellen.** Lena bittet die App, ihr Bescheid zu geben, sobald der Caddy 3 zurück ist.
3. **Hinweis erhalten.** Die Fuhrpark-App meldet Lena um 7:12 Uhr über den Push-Dienst der Mobilplattformen, dass der Caddy 3 frei ist (RQ#1411, RQ#1663).

Weiter mit Schritt 3 des Basic Flows; Lena wählt den Caddy 3.
