---
id: 1685
type: architecture_decision
title: Schlüssel und Rückgabe ohne Netz mit lokaler Warteschlange
status: approved
links:
  addresses: [1633, 1634]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
## Context

In der Tiefgarage des Depots gibt es kein Mobilnetz. Dort holen die Fahrerinnen und Fahrer am Morgen die Fahrzeuge und geben sie am Abend zurück.

## Decision Drivers

- Die eigene Buchung erscheint auch ohne Netz (RQ#1633).
- Eine Rückgabe ohne Netz kommt innerhalb einer Minute nach (RQ#1634).

## Options

- **A:** nur online; in der Tiefgarage hilft ein WLAN.
- **B:** Die App hält die eigenen Buchungen mit der Nummer des Hakens und reicht Aktionen ohne Netz über eine lokale Warteschlange nach.
- **C:** Die App hält eine vollständige Kopie aller Buchungen und gleicht sie in beide Richtungen ab.

## Decision

B. Die App braucht ohne Netz nur die eigenen Buchungen. Eine Warteschlange ist einfach zu bauen und zu testen.

A verliert, weil der Kurierdienst die Tiefgarage nicht verkabeln darf; sie gehört dem Vermieter. C verliert bei Aufwand und Risiko: Ein Abgleich in beide Richtungen bringt viele Konflikte, und jedes Smartphone hielte alle Buchungen aller Personen.

## Consequences

- Gut: Fahrerinnen und Fahrer finden auch ohne Netz Fahrzeug und Haken.
- Schlecht: Eine neue Buchung ohne Netz ist nicht möglich; die App sagt das klar.
- Schlecht: Für Konflikte gibt es in v1 nur eine einfache Regel (CO#1700).
