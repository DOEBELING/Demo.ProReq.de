---
id: 2009
type: change_request
title: Migrate to one type requirement and one type flow (ProReq D308)
kind: editorial_change
status: implemented
priority: 3
commits: [08bab0d70e4c70a7cdf21d9880286c6d1b6fad3a]
links:
  edits: [1069, 1330, 1331, 1332, 1333, 1335, 1336, 1340, 1341, 1345, 1346, 1347, 1350, 1351, 1352, 1353, 1355, 1356, 1357, 1360, 1361, 1362, 1365, 1366, 1370, 1371, 1375, 1376, 1380, 1381, 1500, 1501, 1502, 1503, 1504, 1505, 1506, 1507, 1508, 1509, 1510, 1511, 1512, 1513, 1514, 1515, 1516, 1517, 1518, 1519, 1520, 1521, 1522, 1523, 1524, 1525, 1526, 1527, 1530, 1532, 1602, 1604, 1610, 1611, 1612, 1613, 1614, 1615, 1616, 1617, 1618, 1630, 1631, 1632, 1633, 1634, 1635, 1636, 1637, 1638, 1639, 1640, 1641, 1642, 1643, 1644, 1650, 1652, 1654, 1660, 1661, 1662, 1663, 1664, 1665, 1666, 1667, 1668, 1669, 1670, 1671, 1672, 1681, 1701, 1706, 1707]
source: https://github.com/DOEBELING/demo.proreq.de/commit/08bab0d70e4c70a7cdf21d9880286c6d1b6fad3a
---
Run `proreq migrate` (migration 2026-12-merge-requirement-flow):

- 37 elements become requirements: the 24 system requirements keep their
  kind quality or constraint, the 13 technical rules become constraints
  of level software with their topic. Inline references with the old
  prefix ARC8# now read RQ#, also in the context pages of the
  architecture and in the translations.
- 29 flows: 11 basic flows and 18 alternate flows become flows of kind
  basic and alternate.
- people-and-roles.md: the rights keep their kinds. The architect owns
  and approves requirement:constraint (the former technical rules) and
  approves requirement:quality, the developer approves
  requirement:constraint, the stakeholder supports flow:alternate.

Nothing by hand: every use case has exactly one basic flow, no test case
belongs to a functional requirement, and every former technical rule has
its topic. `proreq check` passes.
