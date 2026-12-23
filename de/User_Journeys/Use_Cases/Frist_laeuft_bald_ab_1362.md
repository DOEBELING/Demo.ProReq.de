---
id: 1362
type: flow
title: Frist läuft bald ab
kind: alternate
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/76
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/backend/documents/src/main/kotlin/DeadlineJob.kt#L18
links:
  belongs_to: [1326]
  fulfils: [1132]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/31
---
Zweigt ab vor Schritt 1 des Basic Flows „Fahrer fristgerecht benennen“ (FL#1360), wenn der Fall am 21.03.2026 noch offen ist.

1. **Warnung erhalten.** Drei Arbeitstage vor Fristende warnt die Fuhrpark-App Petra mit einer Push-Nachricht (RQ#1460, RQ#1663).
2. **Fall vorziehen.** Petra öffnet den Fall aus der Warnung (RQ#1925).

Weiter mit Schritt 2 des Basic Flows. Eine Fahrtenbuchauflage bleibt damit ein Wort aus dem Glossar.
