---
id: 1883
type: ai_rule
title: Nur die Standardstruktur von ProReq
statement: Das Konzept legt keine eigenen Bereiche, Kapitel oder Seiten an, sondern füllt nur die Plätze, die ProReq vorgibt.
status: specified
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/141
---
Wer das Buch liest, soll ProReq so erleben, wie es jedes neue Projekt bekommt. Eine Seite in `context/` füllt deshalb einen Platz der Standardnavigation und trägt dessen Namen, z. B. `scope.md` oder `business-rules.md`. Seiten zu arc42 heißen `NN-name.md` im Ordner `architecture/`, Seiten zur Situationsanalyse liegen im Ordner `communication-strategy/`.

Das Projekt schreibt keine Wurzel-Kapitelseite, keine Kapitelseiten mit `contents` und kein eigenes Schema. Passt ein Thema auf keinen Platz, entsteht ein offener Punkt statt einer neuen Seite. Der Workflow des Buchs prüft die Regel und baut nicht, wenn etwas davon abweicht.
