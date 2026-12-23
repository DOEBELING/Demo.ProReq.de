---
id: 2105
type: use_case
title: Sammelrechnung mit dem Kundenportal
kind: to_be
trigger: Ein Kalendermonat ist zu Ende.
success: Der Geschäftskunde hat seine Sammelrechnung ohne Rückfrage freigegeben.
status: draft
links:
  ordered_children: [2107, 2108]
  supports_goal: [2041]
  replaces: [2038]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
So entsteht eine Sammelrechnung mit dem Kundenportal. Der Ablauf ersetzt die Schritte 7 und 8 von heute (UC#2038). Der Kurierauftrag davor steht in einem eigenen Prozess (UC#2055).

Niemand schreibt mehr Auftragszettel ab. Die Angaben kommen aus den Kurieraufträgen des Monats.

**Regeln der Schritte**

- **Schritt 1:** Jeder Zuschlag nennt seinen Grund (RQ#2104).
