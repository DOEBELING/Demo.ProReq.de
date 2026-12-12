---
type: context_page
title: Sicherheitskonzept
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
# Sicherheitskonzept

Die Seite zeigt, wie sich die Fuhrpark-App gegen Angriffe und Fehler schützt. Was der Kurierdienst an Sicherheit verlangt, steht in Kapitel 7 des Lastenhefts. Wie das Team mit den Daten des Kunden umgeht, regelt die Arbeitsvereinbarung zum Umgang mit Fahrer- und Bußgelddaten (RQ#1047).

## Schutzziele und Ansätze

| Schutzziel | Was geschützt wird | Ansatz |
|---|---|---|
| Vertraulichkeit | Verstöße, Bescheide, Buchungen | Anmeldung mit Firmenkonto und zweitem Faktor (ARC9#1684); jedes Token wird voll geprüft (ARC8#1670); Rollen im Backend, nicht in der App |
| Integrität | Buchungen, Tatzeit, Fahrerbenennung | Zeitpunkte in UTC (ARC8#1660); signierte Versionen nur aus der Pipeline (ARC8#1665) |
| Verfügbarkeit | Buchen am Morgen | zwei Server, stündliche Sicherung, eigene Buchung ohne Netz (ARC9#1685) |

## Die Rechte liegen im Backend

Die App zeigt nur, was das Backend ihr liefert. Fragt eine Fahrerin oder ein Fahrer fremde Verstöße direkt an der Schnittstelle ab, weist das Backend die Anfrage ab (RQ#1644). Ein Test der Schnittstelle prüft das vor jeder Abnahme.

## Sichere Entwicklung

Jeder Merge nach main läuft durch die statische Analyse und die Prüfung der Abhängigkeiten in der Pipeline (ARC8#1664). Die offenen Risiken der Sicherheit führt Kapitel 11, z. B. die Rechte in der Pipeline (CO#1707).
