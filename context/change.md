---
type: context_page
title: Vom Schlüsselbrett zur App
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/104
---
Diese Seite beschreibt, wie der Kurierdienst von der Excel-Liste und dem Schlüsselbrett zur Fuhrpark-App wechselt. Den technischen Teil des Wechsels, etwa die Übernahme der Fahrzeugdaten, beschreibt das Lasten- und Pflichtenheft.

## Veränderungsstrategie

Im Konzept standen drei Wege zur Wahl:

| Weg | Vorteil | Risiko |
|---|---|---|
| Pilot mit 10 Fahrern und 8 Fahrzeugen | wenig Schaden bei Fehlern | zwei Systeme für dieselben Fahrzeuge, Doppelbuchungen |
| Wechsel an einem Tag ohne Rückfallebene | klarer Schnitt | höchstes Risiko: fällt die App aus, steht der Fuhrpark |
| **Wechsel an einem Tag mit Rückfallebene (gewählt)** | alle Fahrzeuge an einer Stelle | etwas Disziplin bei der Rückfallebene nötig |

Die Fuhrparkleitung und die Geschäftsführung wählten den Wechsel an einem Tag mit Rückfallebene. Ein Pilot hätte dieselben Fahrzeuge in zwei Listen geführt. Genau diese Lücken machen heute die Suche nach dem Fahrer zur Tatzeit schwer.

## Übergangszustände

1. **Bis 4. Oktober 2026:** Die Excel-Liste und das Schlüsselbrett gelten wie bisher (BP#1201).
2. **5. Oktober 2026 bis 4. Januar 2027:** v1 ist live (EV#1033). Jede Fahrt wird in der Fuhrpark-App gebucht (BP#1202). Fällt die App aus, schreibt die Fahrerin Name, Fahrzeug und Uhrzeit auf den Zettel am Schlüsselbrett. Die Disposition trägt den Zettel am selben Tag in der App nach. Die Excel-Liste ist ab dem 5. Oktober schreibgeschützt.
3. **Ab 5. Januar 2027:** Der Zettel am Schlüsselbrett fällt weg. Die Haken mit den Nummern der Fahrzeuge bleiben.
4. **Ab v2, geplant April 2027:** Die Monatsauswertung der Tempoverstöße kommt dazu, nach der Betriebsvereinbarung.

## Übergangsanforderungen

Diese Aufgaben enden mit dem Wechsel:

- **Schulung:** Die Disposition zeigt jeder Fahrerin in der Frühbesprechung in fünf Minuten, wie Buchen und Zurückgeben geht. Endet, wenn alle 52 Fahrer einmal gebucht haben.
- **Schulung der Fuhrparkleitung:** eine Stunde für Strafzettel hochladen und Fahrer benennen. Endet mit dem ersten echten Fall.
- **Bereinigen der Excel-Liste:** Die Fuhrparkleitung prüft bis zum 25. September 2026 Kennzeichen, Stellplatz und Haken jedes Fahrzeugs. Endet mit der Übernahme in die App.
- **Offene Strafzettel:** Fälle mit Tatzeit vor dem 5. Oktober bearbeitet die Fuhrparkleitung weiter mit der Excel-Liste (BP#1203). Endet mit dem letzten alten Fall.
- **Rückfallebene:** Zettel am Schlüsselbrett, wie oben. Endet am 4. Januar 2027.

## Veränderungsbereitschaft

- **Menschen:** Vier Fahrer hatten kein eigenes Smartphone. Sie bekommen ein Diensthandy. Einige Fahrer fürchteten eine öffentliche Rangliste. Die Einigung vom 9. April 2026 (EV#1028) und die Betriebsvereinbarung haben diese Sorge weitgehend genommen.
- **Abläufe:** Die Disposition gibt die Vergabe der Fahrzeuge zum großen Teil ab. Sie behält die Reservierung für geplante Touren.
- **Infrastruktur:** Das Depot hat WLAN nur im Büro. Auf dem Hof reicht der Mobilfunk; die IT hat das im September 2026 gemessen.
