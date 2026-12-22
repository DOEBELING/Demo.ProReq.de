---
id: 2063
type: flow
title: Eine Kurierfahrt stornieren
kind: alternate
priority: 2
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2057]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
Zweigt ab in Schritt 9 des Basic Flows „Eine Kurierfahrt zum Festpreis beauftragen“ (FL#2061), wenn die Praxis den Termin des Patienten verschiebt.

1. **Stornieren.** Aylin storniert den Kurierauftrag um 10:50 Uhr (RQ#2077, RQ#2053).
2. **Bestätigung erhalten.** Das Kundenportal bestätigt Aylin, dass die Stornierung nichts kostet (RQ#2078).
3. **Disposition informieren.** Das Kundenportal zeigt der Disposition, dass die Fahrt entfällt (RQ#2079).

Der Use Case endet. Es entsteht keine Fahrt und keine Position auf der Rechnung.
