---
id: 1939
type: requirement
title: Kriterien der Abnahme
kind: constraint
statement: Der Kurierdienst nimmt eine Version erst endgültig ab, wenn alle Testfälle auf der Abnahmeumgebung bestanden sind und kein Fehler der Stufe „kritisch“ oder „hoch“ offen ist.
alternative_topics: [inbetriebnahme]
level: system
classification: stakeholder
effectivity: "<=v1"
status: specified
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/152
---
Dazu kommt die Datenschutz-Folgenabschätzung, die die Version abdecken muss. Sind nur noch Fehler der Stufe „normal“ offen, kann der Kurierdienst die Version unter Vorbehalt abnehmen. Der Vorbehalt nennt die Testfälle, die noch fehlen, und den Termin für den Nachtest. So lief es bei v1 (EV#1015).
