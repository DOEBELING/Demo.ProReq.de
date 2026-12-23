---
id: 2144
type: architecture_decision
title: Der Treuebonus entsteht in der Abrechnung
status: draft
links:
  addresses: [2142, 2143, 2140]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/165
---
## Context

Der Prototyp zählt bei jeder Bestellung Punkte und speichert sie je Person. Der vorläufige Weg ist ein Treuebonus für die Firma (CO#2137). Dafür muss das Kundenportal die zugestellten Sendungen eines Monats kennen.

## Decision Drivers

- Der Treuebonus steht als eigene Zeile auf der Sammelrechnung (RQ#2142).
- Die Finanzbuchhaltung bekommt eine Gutschrift (RQ#2143).
- Gezählt werden zugestellte Sendungen, keine Bestellungen (RQ#2140).

## Options

- **A:** Das Kundenportal berechnet den Treuebonus einmal im Monat, wenn es die Sammelrechnung erstellt.
- **B:** Das Kundenportal führt ein Punktekonto und zählt bei jeder Bestellung.
- **C:** Die Buchhaltung trägt den Treuebonus von Hand ein.

## Decision

A. Beim Erstellen der Sammelrechnung stehen alle zugestellten Sendungen fest. Ein eigener Speicher ist nicht nötig.

B verliert, weil ein Punktekonto stornierte Fahrten zurückrechnen muss und Daten je Person sammelt. C verliert, weil Handarbeit bei 600 Rechnungen Fehler macht. Wählt Heiko Bleifuß Punkte für die Person, gilt diese Entscheidung nicht mehr.

## Consequences

- Gut: Es entstehen keine neuen Daten über Personen.
- Gut: Eine Stornierung braucht keine Sonderbehandlung.
- Schlecht: Der Geschäftskunde sieht den Treuebonus erst am Monatsende.
