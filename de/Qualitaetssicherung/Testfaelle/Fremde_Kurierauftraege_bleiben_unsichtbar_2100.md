---
id: 2100
type: test_case
title: Fremde Kurieraufträge bleiben unsichtbar
preconditions: „A-1005“ gehört zur Firma von „kunde-01“, „B-2001“ zu einer anderen Firma.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „kunde-01“ mit falschem und richtigem zweiten Faktor.
expected_result: In Schritt 1 lehnt das Kundenportal die Anmeldung ab. Nach Schritt 2 zeigt die Liste „A-1005“, aber nicht „B-2001“. In Schritt 3 zeigt das Kundenportal keine Daten von „B-2001“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2067]
  verifies: [2091, 2092]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „kunde-01“ meldet sich mit falschem zweiten Faktor an.
2. „kunde-01“ meldet sich mit richtigem zweiten Faktor an.
3. „kunde-01“ ruft die Adresse von „B-2001“ direkt auf.
