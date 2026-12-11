---
id: 2006
type: change_request
title: 'Safety rule: the demo shows only the default of ProReq (CX#1883)'
kind: content_change
status: implemented
priority: 3
commits: [b38209128371c4de5e8b4401042a8aab51814b85]
links:
  adds: [1883]
source: https://github.com/DOEBELING/demo.proreq.de/commit/b38209128371c4de5e8b4401042a8aab51814b85
---
Der Projektleiter will in der Demo nur den Standard von ProReq sehen.
.github/scripts/default_only.py prüft das vor jedem Build: keine
Wurzel-Kapitelseite, Kontextseiten nur an den Plätzen der
Standardnavigation, arc42-Seiten als NN-name.md, keine eigenen Ordner,
kein contents, part oder group, kein eigenes Schema, in book/ nur
conf.py. Die KI-Regel CX#1883 sagt dem KI-Workflow dasselbe.
