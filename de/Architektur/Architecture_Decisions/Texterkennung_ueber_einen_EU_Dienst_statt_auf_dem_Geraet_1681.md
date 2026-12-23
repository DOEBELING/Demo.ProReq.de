---
id: 1681
type: architecture_decision
title: Texterkennung über einen EU-Dienst statt auf dem Gerät
status: approved
links:
  supersedes: [2189]
  addresses: [1610, 1611, 1638]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/58
---
## Context

Die Fuhrparkleitung fotografiert Strafzettel mit dem Smartphone (EV#1029). Die App soll Kennzeichen, Tatzeit, Aktenzeichen und Frist aus dem Foto lesen. Bescheide kommen von vielen Bußgeldstellen mit verschiedenen Formularen.

## Decision Drivers

- Personendaten liegen im Rechenzentrum des Kurierdienstes (RQ#1610).
- Fotos dienen nur dem festgelegten Zweck (RQ#1611).
- Fotos sind verschlüsselt gespeichert (RQ#1638).
- Die Erkennung muss so gut sein, dass die Fuhrparkleitung selten von Hand nachträgt.

## Options

- **A:** Texterkennung auf dem Smartphone mit der Bibliothek der Plattform.
- **B:** Texterkennung über einen Dienst mit Rechenzentren nur in der EU, mit Vertrag zur Auftragsverarbeitung.
- **C:** eine eigene Texterkennung im Rechenzentrum des Kurierdienstes.

## Decision

B. Im Test mit 40 alten Bescheiden las der EU-Dienst 96 % der Felder richtig, die Erkennung auf dem Gerät nur 71 %. Die Tatzeit war auf dem Gerät besonders oft falsch, und die Tatzeit entscheidet über den Fahrer.

A verliert bei der Qualität der Erkennung. C verliert bei den Kosten: Eigene Modelle für Formulare zu trainieren, lohnt sich bei etwa 40 Bescheiden im Monat nicht. Die Datenschutzbeauftragte Dr. Miriam Sauer (PE#1112) hat B im Workshop zur DSFA geprüft (EV#1027). Bedingungen: Der Dienst speichert nichts, und die App entfernt die EXIF-Daten vorher (RQ#1662).

## Consequences

- Gut: Die Fuhrparkleitung trägt bei 96 % der Felder nichts von Hand ein.
- Schlecht: Das Foto verlässt für Sekunden das Rechenzentrum des Kurierdienstes. Das ist eine Ausnahme von der Vorgabe zum Speicherort (RQ#1610), die die Geschäftsführung freigegeben hat (CO#1701).
- Schlecht: Ohne den Dienst muss die Fuhrparkleitung alle Felder von Hand eintragen.
