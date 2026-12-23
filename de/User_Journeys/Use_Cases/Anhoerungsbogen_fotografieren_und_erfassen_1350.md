---
id: 1350
type: flow
title: Anhörungsbogen fotografieren und erfassen
kind: basic
priority: 1
effectivity: "<=v1"
status: specified
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/52
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/TicketUpload.kt#L38
links:
  belongs_to: [1324]
  fulfils: [1132]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
Auslöser: Am 17.03.2026 gibt Sandra Petra einen Anhörungsbogen der Stadt Fürth. Er betrifft „N-BF 412“ am 03.03.2026 um 14:37 Uhr.

1. **Anmelden.** Petra meldet sich mit ihrem Firmenkonto an (UC#1329).
2. **Brief fotografieren.** Petra fotografiert den Anhörungsbogen mit ihrem Smartphone (RQ#1435, RQ#1662).
3. **Angaben erkennen.** Die Fuhrpark-App liest Kennzeichen, Tatzeit, Tatort und Art des Verstoßes aus dem Foto (RQ#1436, RQ#1934).
4. **Angaben prüfen.** Petra prüft die Angaben: „N-BF 412“, 03.03.2026, 14:37 Uhr, Fürth, 23 km/h zu schnell innerorts (RQ#1437).
5. **Fall anlegen.** Die Fuhrpark-App legt den Fall mit dem Foto als Beleg an (RQ#1439, RQ#1237, RQ#1638).
6. **Frist zeigen.** Die Fuhrpark-App zeigt die Frist für die Antwort: fünf Arbeitstage ab Eingang, also bis 24.03.2026 (RQ#1438, RQ#1236). Der Brief ist erfasst, und die Frist läuft sichtbar mit.
