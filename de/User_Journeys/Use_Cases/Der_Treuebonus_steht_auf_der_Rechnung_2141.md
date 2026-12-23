---
id: 2141
type: flow
title: Der Treuebonus steht auf der Rechnung
kind: alternate
priority: 3
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2108]
  fulfils: [2034]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/165
---
Zweigt ab in Schritt 4 des Basic Flows „Eine Sammelrechnung ohne Rückfrage freigeben“ (FL#2111), wenn das Dentallabor im Mai mindestens 20 Sendungen hatte.

1. **Treuebonus sehen.** Das Kundenportal zeigt Aylin den Treuebonus für 22 Sendungen als eigene Zeile (RQ#2142, RQ#2140).
2. **Chefin informieren.** Aylin zeigt ihrer Chefin die Gutschrift für die Firma.
3. **Gutschrift buchen.** Das Kundenportal übergibt den Treuebonus mit der Sammelrechnung an die Finanzbuchhaltung (RQ#2143).

Weiter mit Schritt 5 des Basic Flows.
