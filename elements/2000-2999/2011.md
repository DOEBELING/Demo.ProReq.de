---
id: 2011
type: change_request
title: Migrate to one type person group and one type need (ProReq D308)
kind: editorial_change
status: implemented
priority: 3
commits: [97295e51b8dbae67729ae030db5f7cdaeed66956]
links:
  edits: [1057, 1120, 1121, 1122, 1123, 1124, 1125, 1126, 1127, 1130, 1131, 1132, 1133, 1134, 1135, 1140, 1141, 1142, 1143, 1144, 1145, 1146, 1147, 1210, 1211, 1212, 1213, 1301, 1302, 1303, 1304, 1811]
source: https://github.com/DOEBELING/demo.proreq.de/commit/97295e51b8dbae67729ae030db5f7cdaeed66956
---
Run proreq migrate 2026-12-merge-person-group-need: the actors are person
groups of kind actor; a person group's purchase_role is its subkind and its
link plays the link same_people_as; the motives are needs of kind motive,
the needs of kind requirement_need with their need_kind as subkind. Old CX#
references of actors now read PE#.
