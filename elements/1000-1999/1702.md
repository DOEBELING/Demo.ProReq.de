---
id: 1702
type: occurrence
title: Ein verlorenes Smartphone zeigt Buchungen und Strafzettel
kind: risk
status: identified
probability: 2
impact: 3
category: security
links:
  affects: [1633, 1650]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
Die App hält die eigenen Buchungen auch ohne Netz (RQ#1633). Die Fuhrparkleitung hat zudem Strafzettel mit Namen und Anschrift auf dem Gerät. Wer ein entsperrtes Firmen-Smartphone findet, sieht diese Daten.

**Wenn nichts geschieht:** Personendaten von Beschäftigten werden offengelegt; der Kurierdienst müsste das nach Art. 33 DSGVO melden.

**Vorgeschlagene Maßnahmen:**

- Die App öffnet Strafzettel nur nach erneuter Entsperrung mit Fingerabdruck oder Gesicht.
- Die IT sperrt ein gemeldetes Gerät aus der Ferne über die Geräteverwaltung.
- Die Sitzung endet nach 14 Stunden (RQ#1637).

Das Risiko gehört dem Kurierdienst; Petra Wendel (PE#1106) entscheidet über die Maßnahmen.
