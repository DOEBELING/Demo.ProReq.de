---
id: 2189
type: architecture_decision
title: Texterkennung auf dem Smartphone
status: retired
links:
  addresses: [1610]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/168
---
## Context

Die Fuhrparkleitung fotografiert Strafzettel mit dem Smartphone. Die App soll Kennzeichen und Tatzeit aus dem Foto lesen.

## Decision Drivers

- Personendaten bleiben im Rechenzentrum des Kurierdienstes (RQ#1610).
- Die Erkennung kostet nichts je Foto.

## Options

- **A:** Texterkennung auf dem Smartphone mit der Bibliothek der Plattform.
- **B:** Texterkennung über einen Dienst in der EU.

## Decision

A, vorläufig bis zum Test mit echten Bescheiden. Das Foto verlässt so das Gerät nur in Richtung des Kurierdienstes.

**Abgelöst:** Im Test mit 40 alten Bescheiden las das Gerät nur 71 % der Felder richtig. Seitdem gilt die Entscheidung für den EU-Dienst (ARC9#1681).

## Consequences

- Gut: Kein weiterer Anbieter bekommt das Foto.
- Schlecht: Die Tatzeit ist oft falsch, und sie entscheidet über den Fahrer.
