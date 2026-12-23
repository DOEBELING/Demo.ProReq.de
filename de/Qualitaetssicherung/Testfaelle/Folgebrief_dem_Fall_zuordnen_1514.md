---
id: 1514
type: test_case
title: Folgebrief dem Fall zuordnen
preconditions: Es gibt einen Fall mit dem Aktenzeichen „TEST-2026-0412“ und einem Beleg.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testfoto „bescheid-01.jpg“ mit dem Aktenzeichen „TEST-2026-0412“.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1352]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/76
---
1. **Folgebrief hochladen.** fuhrpark-01 lädt „bescheid-01.jpg“ hoch (RQ#1442).
   - Erwartet: Die App legt keinen neuen Fall an.
2. **Zuordnung bestätigen.** fuhrpark-01 bestätigt die Zuordnung.
   - Erwartet: Der bestehende Fall hat zwei Belege.
