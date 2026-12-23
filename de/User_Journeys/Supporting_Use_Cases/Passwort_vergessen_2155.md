---
id: 2155
type: flow
title: Passwort vergessen
kind: alternate
priority: 2
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2060]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
Zweigt ab in Schritt 1 des Basic Flows „Mit dem Kundenkonto anmelden“ (FL#2067), wenn die Person ihr Passwort nicht mehr weiß.

1. **Hilfe anfordern.** Aylin gibt ihre E-Mail-Adresse ein.
2. **Antwort bekommen.** Das Kundenportal antwortet immer gleich, auch bei einer unbekannten Adresse (RQ#2168).
3. **Neues Passwort setzen.** Aylin öffnet den Link aus der E-Mail und setzt ein neues Passwort (RQ#2164, RQ#2165).
