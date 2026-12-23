---
id: 2154
type: flow
title: Einen Zugang sperren
kind: alternate
priority: 2
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2152]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
Zweigt ab in Schritt 1 des Basic Flows „Einen Zugang für eine Kollegin anlegen“ (FL#2153), wenn eine Person die Firma verlässt.

1. **Zugang wählen.** Aylin wählt den Zugang des früheren Kollegen aus.
2. **Sperren.** Das Kundenportal beendet seine Sitzung und lässt keine neue Anmeldung zu (RQ#2166).
3. **Verwaltung behalten.** Das Kundenportal verhindert, dass Aylin den letzten Zugang mit dem Recht „Zugänge verwalten“ sperrt (RQ#2167).
