---
id: 1357
type: flow
title: Fahrer bestreitet den Verstoß
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/71
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/booking/src/main/kotlin/Objection.kt#L29
links:
  belongs_to: [1325]
  fulfils: [1134]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/30
---
Zweigt ab in Schritt 5 des Basic Flows „Fahrer aus der Buchung ermitteln“ (FL#1355), wenn Dennis sagt, dass er zur Tatzeit nicht gefahren ist.

1. **Einwand begründen.** Dennis bestreitet die Fahrt und schreibt: „Übergabe an einen Kollegen um 14 Uhr in Fürth.“ (RQ#1451)
2. **Einwand prüfen.** Petra liest den Einwand neben der Buchung und fragt bei Gökhan nach.
3. **Neu zuordnen.** Petra ordnet den Fall dem Kollegen zu, der den Sprinter 7 ab 14 Uhr gefahren ist.

Weiter mit Schritt 4 des Basic Flows, jetzt für den Kollegen.
