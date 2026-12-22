---
id: 2008
type: change_request
title: Migrate to one type goal and one type rule (ProReq D308)
kind: editorial_change
status: implemented
priority: 3
commits: [c7867ed2c06434eaa3fd6b17e62737c8256ffc9f]
links:
  edits: [1021, 1022, 1031, 1040, 1041, 1042, 1043, 1044, 1045, 1046, 1047, 1048, 1049, 1050, 1054, 1120, 1121, 1122, 1123, 1124, 1125, 1126, 1127, 1150, 1151, 1152, 1160, 1161, 1162, 1163, 1220, 1221, 1222, 1223, 1224, 1225, 1230, 1231, 1232, 1233, 1234, 1235, 1236, 1237, 1238, 1239, 1240, 1310, 1311, 1312, 1318, 1319, 1320, 1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329, 1667, 1790, 1791, 1792, 1793, 1794, 1795, 1796, 1797, 1798, 1799, 1800, 1801, 1802, 1812, 1813, 1880, 1881, 1882]
source: https://github.com/DOEBELING/demo.proreq.de/commit/c7867ed2c06434eaa3fd6b17e62737c8256ffc9f
---
Run `proreq migrate` (migration 2026-12-merge-goal-rule) and do by hand what
it cannot do:

- 38 elements: communication goals become goals of kind communication_goal;
  business rules, brand rules and working agreements become rules of their
  kind; business rules lose effectivity and implementation, rule_kind is the
  subkind. Inline references with the old prefixes CS# and WA# of these
  elements now read RQ# or GO#, also in the translations.
- people-and-roles.md: the rights name goal and rule.
- By hand: the objective of the six business goals moves from the text into
  measure, start value, target value and due date, with English translations;
  the 13 brand rules get their subkind (logo, colour, typeface, icons,
  language, application).
