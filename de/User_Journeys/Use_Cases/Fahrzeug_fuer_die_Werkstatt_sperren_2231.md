---
id: 2231
type: flow
title: Fahrzeug für die Werkstatt sperren
kind: alternate
effectivity: "<=v1"
status: draft
links:
  belongs_to: [1322]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/148
---
Zweigt ab in Schritt 2 des Basic Flows „Den Fuhrpark auf einen Blick sehen“ (FL#1340), wenn Petra weiß, dass der Sprinter 9 am nächsten Tag zur Hauptuntersuchung muss.

1. **Fahrzeug wählen.** Petra wählt in der Übersicht den Sprinter 9.
2. **Sperre eintragen.** Petra sperrt den Sprinter 9 für den nächsten Tag von 8:00 bis 12:00 Uhr und gibt als Grund „Hauptuntersuchung“ an (RQ#1923).
3. **Sperre zeigen.** Die Fuhrpark-App zeigt den Sprinter 9 in dieser Zeit als gesperrt, mit dem Grund.

Der Use Case endet; niemand plant den Sprinter 9 für diese Zeit ein.
