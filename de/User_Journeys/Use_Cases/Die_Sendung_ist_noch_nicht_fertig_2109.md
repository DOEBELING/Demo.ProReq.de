---
id: 2109
type: flow
title: Die Sendung ist noch nicht fertig
kind: alternate
priority: 2
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2058]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
Zweigt ab in Schritt 2 des Basic Flows „Eine Sendung abholen und zustellen“ (FL#2064), wenn die Krone noch im Ofen liegt.

1. **Wartezeit starten.** Lena startet die Wartezeit um 11:10 Uhr (RQ#2113).
2. **Wartezeit beenden.** Lena übernimmt die Krone um 11:24 Uhr und beendet die Wartezeit.
3. **Zuschlag vermerken.** Die Fuhrpark-App vermerkt am Kurierauftrag 14 Minuten Wartezeit und den Zuschlag (RQ#2114, RQ#2103).

Weiter mit Schritt 2 des Basic Flows.
