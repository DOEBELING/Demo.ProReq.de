---
id: 2173
type: test_case
title: Zugang sperren und Verwaltung behalten
preconditions: „kunde-01“ hat als Einziger das Recht „Zugänge verwalten“. „kunde-03“ gehört zur selben Firma und ist angemeldet.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonten „kunde-01“ und „kunde-03“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2154]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. **Zugang sperren.** „kunde-01“ sperrt den Zugang „kunde-03“ (RQ#2166).
   - Erwartet: Spätestens nach einer Minute ist die Sitzung von „kunde-03“ beendet.
2. **Gesperrt anmelden.** „kunde-03“ versucht, sich neu anzumelden.
   - Erwartet: Das Kundenportal lehnt die Anmeldung ab.
3. **Eigenen Zugang sperren.** „kunde-01“ versucht, den eigenen Zugang zu sperren (RQ#2167).
   - Erwartet: Das Kundenportal lehnt das Sperren ab und nennt den Grund.
