---
id: 1701
type: occurrence
title: Fotos von Bescheiden verlassen kurz das Rechenzentrum
kind: risk
status: accepted
probability: 2
impact: 4
category: security
links:
  affects: [1681, 1604, 1610]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/58
---
Für die Texterkennung geht das Foto eines Bescheids an einen Dienst in der EU (CX#1604). Ein Bescheid nennt Name, Anschrift und Verstoß einer Person. Ein Fehler beim Anbieter könnte diese Daten offenlegen.

**Wenn nichts geschieht:** Eine Datenpanne müsste der Kurierdienst nach Art. 33 DSGVO in 72 Stunden melden; das Vertrauen der Fahrerinnen und Fahrer litte.

**Maßnahmen:** Vertrag zur Auftragsverarbeitung mit Speicherung null; Übertragung nur verschlüsselt; die App entfernt EXIF-Daten (RQ#1662); der Dienst sieht weder Buchung noch Namen aus der App.

**Entscheidung:** Heiko Bleifuß (PE#1105) trägt als Geschäftsführer das Risiko. Er hat es am 26. März 2026 auf Empfehlung der Datenschutzbeauftragten mit diesen Maßnahmen akzeptiert (EV#1027).
