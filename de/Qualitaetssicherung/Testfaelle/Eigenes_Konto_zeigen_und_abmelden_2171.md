---
id: 2171
type: test_case
title: Eigenes Konto zeigen und abmelden
preconditions: Das Firmenkonto von „Jörg Müller“ hat die Kennung „joerg.mueller“ und die Rolle „Fahrer“. Auf dem Smartphone liegt eine Buchung von ihm.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „joerg.mueller“.
expected_result: In Schritt 1 zeigt die App „Jörg Müller“, „joerg.mueller“, „Fahrer“ und die IT als Ansprechpartner. Nach Schritt 2 enthält der Speicher der App keine Buchung mehr.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2151]
  verifies: [2156, 2157, 2158, 2159, 2160]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. „joerg.mueller“ öffnet die Seite „Mein Konto“.
2. „joerg.mueller“ meldet sich ab.
