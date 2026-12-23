---
id: 2100
type: test_case
title: Fremde Kurieraufträge bleiben unsichtbar
preconditions: „A-1005“ gehört zur Firma von „kunde-01“, „B-2001“ zu einer anderen Firma.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“ mit falschem und richtigem zweiten Faktor.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2067]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. **Falschen Faktor eingeben.** „kunde-01“ meldet sich mit falschem zweiten Faktor an (RQ#2091).
   - Erwartet: Das Kundenportal lehnt die Anmeldung ab.
2. **Richtigen Faktor eingeben.** „kunde-01“ meldet sich mit richtigem zweiten Faktor an (RQ#2092).
   - Erwartet: Die Liste zeigt „A-1005“, aber nicht „B-2001“.
3. **Fremden Auftrag aufrufen.** „kunde-01“ ruft die Adresse von „B-2001“ direkt auf (RQ#2092).
   - Erwartet: Das Kundenportal zeigt keine Daten von „B-2001“.
