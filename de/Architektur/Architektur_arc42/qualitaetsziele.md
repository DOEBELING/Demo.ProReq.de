---
type: context_page
title: Überblick und Qualitätsziele
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
arc42_chapter: 1
---
# Überblick und Qualitätsziele

Die Fuhrpark-App zeigt, wer welches Firmenfahrzeug gebucht hat, und findet zu einem Strafzettel den Fahrer zur Tatzeit. Was die App für wen leistet, erzählen die User Journeys und Use Cases in Bereich 6. Was der Kurierdienst von der App verlangt, steht im Lastenheft in Bereich 8.

## Qualitätsziele

Vier Qualitätsanforderungen prägen die Architektur am stärksten. Jedes Ziel ist ein messbares Szenario; die übrigen stehen in Kapitel 7 des Lastenhefts.

| Rang | Qualitätsziel | Szenario |
|---|---|---|
| 1 | Vertraulichkeit der Verstöße | Fremde Verstöße bleiben verborgen, auch beim direkten Aufruf der Schnittstelle (RQ#1644). |
| 2 | Buchung auch ohne Netz | Die App zeigt die eigene Buchung mit Haken am Schlüsselbrett in der Tiefgarage ohne Netz (RQ#1633). |
| 3 | Schnelle Buchung am Morgen | 30 Personen buchen gleichzeitig; jede Buchung ist in zwei Sekunden bestätigt (RQ#1630). |
| 4 | Verfügbar in der Servicezeit | Das Backend ist von 5 bis 22 Uhr zu 99,5 % verfügbar (RQ#1632). |

Die Reihenfolge hat einen Grund. Ein langsamer Morgen ärgert, ein offengelegter Verstoß zerstört das Vertrauen von Belegschaft und Betriebsrat. Wie die Lösung jedes Ziel erreicht, zeigt die Lösungsstrategie.
