---
id: 1324
type: use_case
title: Strafzettel hochladen
primary_actor: 1303
goal: Petra hat den Strafzettel mit seinen Angaben als Beleg erfasst, und die Frist läuft sichtbar mit.
narrative_level: fully_described
priority: 1
effectivity: "<=v1"
status: approved
process_steps:
  1204: [2, 3]
links:
  includes: [1329]
  supporting_actor: [1301, 1604]
  fulfils: [1132, 1135, 1210]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/29
---
Die Fuhrparkleitung fotografiert einen Strafzettel am Tag des Eingangs. Die App liest die Angaben zum Verstoß und legt den Fall mit dem Foto als Beleg an.
