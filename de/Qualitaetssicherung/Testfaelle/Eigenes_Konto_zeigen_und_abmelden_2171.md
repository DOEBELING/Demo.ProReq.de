---
id: 2171
type: test_case
title: Eigenes Konto zeigen und abmelden
preconditions: Das Firmenkonto von „Jörg Müller“ hat die Kennung „joerg.mueller“ und die Rolle „Fahrer“. Auf dem Smartphone liegt eine Buchung von ihm.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: Testkonto „joerg.mueller“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2151]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. **Eigenes Konto öffnen.** „joerg.mueller“ öffnet die Seite „Mein Konto“ (RQ#2156, RQ#2157, RQ#2158, RQ#2159).
   - Erwartet: Die App zeigt „Jörg Müller“, „joerg.mueller“, „Fahrer“ und die IT als Ansprechpartner.
2. **Abmelden.** „joerg.mueller“ meldet sich ab (RQ#2160).
   - Erwartet: Der Speicher der App enthält keine Buchung mehr.
