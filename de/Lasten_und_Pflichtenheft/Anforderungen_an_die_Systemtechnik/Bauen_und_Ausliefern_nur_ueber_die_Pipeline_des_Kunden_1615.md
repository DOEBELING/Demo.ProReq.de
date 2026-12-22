---
id: 1615
type: requirement
title: Bauen und Ausliefern nur über die Pipeline des Kunden
kind: constraint
statement: Jede Version der Fuhrpark-App muss über die GitLab-Pipeline des Kurierdienstes gebaut und ausgeliefert werden.
description: 'Vorgabe der IT des Kurierdienstes (EV#1026). Sie gilt für die App und für das Backend. Folge für die Architektur: kein Build auf Rechnern der Agentur, keine eigene Pipeline für Produktion. Der Ablauf steht in der Verteilungssicht.'
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/4
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
---

