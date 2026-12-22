---
id: 2010
type: change_request
title: Migrate to one type use case with ordered children (ProReq D308, D310)
kind: editorial_change
status: implemented
priority: 3
commits: [291e1a5360a3bae7df2d920a86bb74d878aa910a]
links:
  edits: [1023, 1201, 1202, 1203, 1204, 1205, 1210, 1231, 1310, 1311, 1312, 1318, 1319, 1320, 1321, 1322, 1323, 1324, 1325, 1326, 1327, 1328, 1329]
source: https://github.com/DOEBELING/demo.proreq.de/commit/291e1a5360a3bae7df2d920a86bb74d878aa910a
---
Run proreq migrate 2026-12-merge-use-case: the user journeys, the supporting
use case and the business processes are use cases of kind user_journey,
supporting, as_is or to_be. The journeys list their use cases and the to-be
processes the use cases of their steps in links.ordered_children; the stages
(stages, journey_stages) and the links serves and supports are gone. Old
UJ# and BP# references now read UC#.
