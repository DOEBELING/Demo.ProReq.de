---
id: 2097
type: test_case
title: Abholung und Zustellung mit Unterschrift
preconditions: „A-1003“ gehört zur Tour von „fahrerin-01“ und ist beauftragt.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „fahrerin-01“ und „kunde-01“; Empfängerin „Dr. Muster“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2064]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. **Kurieraufträge öffnen.** „fahrerin-01“ öffnet die Kurieraufträge der Tour (RQ#2080).
   - Erwartet: Abholort, Zielort und Zeitfenster stehen da.
2. **Abholung melden.** „fahrerin-01“ meldet die Abholung von „A-1003“ (RQ#2081, RQ#2084).
   - Erwartet: Das Kundenportal zeigt in höchstens einer Minute „abgeholt“.
3. **Ohne Unterschrift zustellen.** „fahrerin-01“ meldet die Zustellung ohne Unterschrift (RQ#2082).
   - Erwartet: Die Fuhrpark-App verlangt die Unterschrift.
4. **Mit Unterschrift zustellen.** „Dr. Muster“ unterschreibt, und „fahrerin-01“ meldet die Zustellung noch einmal (RQ#2083).
   - Erwartet: Das Kundenportal zeigt „zugestellt“ und „Dr. Muster“.
