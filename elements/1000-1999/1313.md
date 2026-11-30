---
id: 1313
type: open_point
title: Ist der Hinweis auf ein unlesbares Foto in 10 Sekunden machbar?
status: open
priority: 2
category: technical
links:
  affects: [1440]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/128
---
Der Testfall „Unlesbares Foto führt zur Eingabe von Hand“ (TC#1513) schlägt seit November 2026 fehl. Der Texterkennungsdienst antwortet bei schlechten Fotos erst nach bis zu 60 Sekunden, und die App wartet so lange.

**Optionen**

- **A (empfohlen):** Die App bricht die Texterkennung nach 10 Sekunden ab und zeigt die Felder für die Eingabe von Hand. Aufwand etwa ein Personentag.
- **B:** Die Anforderung erlaubt 60 Sekunden. Petra wartet dann bei jedem schlechten Foto eine Minute.

**Vorläufige Annahme:** Option A, bis Petra Wendel entscheidet. Sie entscheidet bis zum 8. Januar 2027, damit die Korrektur zum Nachtest fertig ist (EV#2025). An diesem Testfall hängt der Vorbehalt der Abnahme von v1 (EV#1015).
