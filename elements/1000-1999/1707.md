---
id: 1707
type: occurrence
title: Rechte in der Pipeline erlauben signierte Versionen
kind: risk
status: identified
probability: 1
impact: 5
category: security
links:
  affects: [1615, 1665]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
---
Die Pipeline des Kurierdienstes signiert App und Backend (RQ#1665). Wer dort Rechte zum Pflegen des Projekts hat, kann eine Version mit fremdem Code signieren lassen.

**Wenn nichts geschieht:** Eine manipulierte App auf 52 Smartphones könnte Buchungen und Bescheide abgreifen.

**Vorgeschlagene Maßnahmen:** Geschützter Zweig main mit Review durch eine zweite Person; nur zwei Personen mit Rechten zum Pflegen; der Signaturschlüssel liegt im Tresor der Pipeline und ist nur im Schritt „Signieren“ lesbar. Felix Rademacher (PE#1111) prüft die Rechte jedes Quartal.
