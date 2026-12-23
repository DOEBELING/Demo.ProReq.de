---
id: 1360
type: flow
title: Fahrer fristgerecht benennen
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/74
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/HearingAnswer.kt#L51
links:
  belongs_to: [1326]
  fulfils: [1132, 1135]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/31
---
Auslöser: Dennis hat die Fahrt bestätigt. Die Frist des Anhörungsbogens endet am 24.03.2026.

1. **Fall öffnen.** Petra öffnet am 19.03.2026 den bestätigten Fall von Dennis (RQ#1639).
2. **Antwort vorbereiten.** Die Fuhrpark-App füllt die Angaben zu Dennis für die Antwort aus (RQ#1455).
3. **Antwort prüfen.** Petra prüft Name und Anschrift von Dennis.
4. **Antwort senden.** Petra schickt die Antwort an die Bußgeldstelle Fürth (RQ#1236).
5. **Versand festhalten.** Petra hält in der Fuhrpark-App fest, dass sie am 19.03.2026 geantwortet hat (RQ#1456, RQ#1926).
6. **Buchhaltung informieren.** Die Fuhrpark-App gibt den Fall mit dem Beleg an Sandra weiter (RQ#1457). Der Fahrer zur Tatzeit ist fristgerecht benannt.
