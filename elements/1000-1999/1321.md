---
id: 1321
type: use_case
title: Fahrzeug reservieren
primary_actor: 1302
goal: Gökhan hat für eine geplante Tour ein Fahrzeug gesichert, das bei Tourbeginn bereitsteht.
narrative_level: essential_outline
priority: 1
effectivity: "<=v1"
status: approved
process_steps:
  1202: [2, 4]
links:
  includes: [1329]
  supporting_actor: [1301, 1602]
  fulfils: [1130, 1211]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/25
---
Die Disposition reserviert ein Fahrzeug für eine geplante Tour am selben Tag. Die Fahrerin oder der Fahrer übernimmt die Reservierung später beim Abholen. Eine Reservierung über Nacht ist noch offen (CO#1062).
