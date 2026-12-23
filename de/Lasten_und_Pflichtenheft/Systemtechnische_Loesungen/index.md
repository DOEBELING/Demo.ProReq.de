---
type: context_page
title: Bausteine, technische Regeln und Entscheidungen
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/155
---
# Bausteine, technische Regeln und Entscheidungen

Die Seite sagt, wie die Lösung das Lastenheft erfüllt. Die Fuhrpark-App (ARC5#1650) spricht nur mit dem Backend (ARC5#1651); das Backend spricht mit den Systemen in Kapitel 4. Alle Bausteine und ihre Entscheidungen zeigt der Bereich „Architektur“ nach arc42, zum Beispiel Kotlin Multiplatform statt zwei nativer Apps (ARC9#1680) und die lokale Warteschlange ohne Netz (ARC9#1685).

Diese Seite hält fest, was für alle Entwicklerinnen und Entwickler gilt: die technischen Regeln des Teams und die Entscheidungen der Architektur. Die Randbedingungen des Kurierdienstes stehen in Kapitel 5, die konkrete Technik in Kapitel 10.

## Technische Regeln

```{elements}
:type: requirement:constraint
:topic: abhaengigkeiten, anmeldung, auswertung, barrierefreiheit, datenschutz, feature-flags, fehlerbehandlung, offline, pipeline, schnittstellen, test, zeit
```

## Entscheidungen

```{elements}
:type: architecture_decision
```
