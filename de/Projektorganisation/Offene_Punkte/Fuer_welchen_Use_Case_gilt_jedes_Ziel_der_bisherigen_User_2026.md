---
id: 2026
type: open_point
title: Für welchen Use Case gilt jedes Ziel der bisherigen User Journeys?
status: resolved
priority: 3
links:
  affects: [1312, 1225, 1222, 1324, 1327, 1328, 1319]
source: ProReq migration 2026-12-user-journey-type
---
Das Ziel, für das etwas gebaut wird, nennt jetzt nur noch der Use Case, nicht mehr die User Journey. Ein Skript kann nicht wissen, für welchen Use Case das Ziel einer Journey gedacht war:

- „Jedes Bußgeld ist vollständig belegt“ (GO#1225) der User Journey „Der Monatsabschluss im Fuhrpark“ (UJ#1312) steht jetzt an 3 Use Cases: „Tempoverstöße des Monats auswerten“ (UC#1327), freigegeben; „Eigene Verstöße einsehen“ (UC#1328), freigegeben; „Schutzengel des Monats ehren“ (UC#1319).

Ein als freigegeben markierter Use Case behält seine Freigabe, obwohl ein Ziel dazugekommen ist. Prüfe, ob die Freigabe noch passt.

**Frage:** Welcher dieser Use Cases erreicht das jeweilige Ziel wirklich?

- **A (empfohlen):** Das Ziel nur an den Use Cases behalten, die es erreichen, an den anderen entfernen.
- **B:** Es an allen behalten.

**Entscheidung:** Option A, 23. Dezember 2026. „Jedes Bußgeld ist vollständig belegt“ (GO#1225) steht nur noch am Use Case „Strafzettel hochladen“ (UC#1324), denn dort entsteht der Beleg. „Tempoverstöße des Monats auswerten“ (UC#1327) und „Eigene Verstöße einsehen“ (UC#1328) dienen dem Ziel „Ein Drittel weniger Tempoverstöße“ (GO#1222). „Schutzengel des Monats ehren“ (UC#1319) nennt kein Ziel mehr.
