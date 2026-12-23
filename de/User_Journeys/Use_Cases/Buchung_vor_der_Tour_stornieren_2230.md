---
id: 2230
type: flow
title: Buchung vor der Tour stornieren
kind: alternate
effectivity: "<=v1"
status: draft
links:
  belongs_to: [1320]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/148
---
Zweigt ab nach Schritt 8 des Basic Flows „Ein freies Fahrzeug sofort buchen“ (FL#1330), wenn Lenas Tour nach Fürth kurz vor dem Start ausfällt.

1. **Buchung stornieren.** Lena storniert ihre Buchung um 6:50 Uhr in der Fuhrpark-App (RQ#1922).
2. **Fahrzeug freigeben.** Die Fuhrpark-App zeigt das Fahrzeug sofort wieder allen als frei.
3. **Stornierung sehen.** Gökhan sieht in der Übersicht, wer die Buchung wann storniert hat.

Der Use Case endet; das Fahrzeug steht für die nächste Tour bereit.
