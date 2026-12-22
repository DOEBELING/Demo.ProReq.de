---
type: context_page
title: Umgebungen und Pipeline
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
arc42_chapter: 7
---
# Umgebungen und Pipeline

Die Fuhrpark-App läuft an zwei Orten: auf den Firmen-Smartphones und im Rechenzentrum des Kurierdienstes in Nürnberg. Gebaut und ausgeliefert wird nur über die GitLab-Pipeline des Kurierdienstes (RQ#1615). Die Seite zeigt, welcher Baustein wo läuft, welche Umgebungen es gibt und wie eine Version dorthin kommt.

## Wo die Bausteine laufen

| Baustein | Ort | Grund |
|---|---|---|
| Fuhrpark-App (ARC5#1650) | Firmen-Smartphones mit iOS ab 17 und Android ab 12 | Vorgabe der Geräte (RQ#1613, RQ#1614) |
| Backend (ARC5#1651) mit allen Diensten | je ein Container auf der Container-Plattform des Kurierdienstes, zwei Server | Speicherort (RQ#1610); zwei Server, damit ein Ausfall keinen Stillstand bringt |
| Datenbank | relationale Datenbank auf der Plattform, mit stündlicher Sicherung des Protokolls | höchstens eine Stunde Datenverlust (RQ#1641) |
| Fotos der Strafzettel | verschlüsselte Dateiablage auf der Plattform | Verschlüsselung (RQ#1638) |

Die App erreicht das Backend aus dem Mobilnetz. Deshalb nimmt ein Proxy in der DMZ des Kurierdienstes nur HTTPS auf Port 443 an und leitet es an das Backend weiter. Die Kanäle zu den Nachbarsystemen stehen im technischen Kontext.

Die App kommt über die Verteilung der beiden App-Stores für Firmen auf die Geräte. Sie ist nur für Geräte des Kurierdienstes sichtbar, und die Geräteverwaltung der IT installiert sie.

## Umgebungen

| Umgebung | Zweck | Nachbarsysteme | Daten |
|---|---|---|---|
| Entwicklung | Arbeit am eigenen Rechner | Mocks (RQ#1668) | erfundene Daten (RQ#1667) |
| Test | automatische Tests nach jedem Merge | Mocks | erfundene Daten; echte Bescheide nur nach der Arbeitsvereinbarung zu Fahrerdaten (RQ#1047) |
| Abnahme | Abnahme durch die Fuhrparkleitung, Lasttests | echter Texterkennungsdienst, Testmandant des Firmenkontos | erfundene Daten |
| Produktion | Betrieb | alle echten Dienste | echte Daten |

Test und Abnahme liegen auf derselben Plattform wie die Produktion, aber in eigenen Bereichen. Der wichtigste Unterschied: Die Testumgebung kennt die echte Texterkennung nicht. Dieses Risiko ist im November 2026 eingetreten (CO#1706); seitdem laufen Muster neuer Formulare auf der Abnahmeumgebung.

## Der Weg einer Version

Der Code liegt im Repository der Fuhrpark-App und wird in das GitLab des Kurierdienstes gespiegelt. Dort startet jeder Merge nach main die Pipeline (RQ#1664):

1. **Bauen.** Die Pipeline baut App und Backend aus dem gespiegelten Stand.
2. **Testen.** Unit- und Integrationstests laufen gegen die Mocks.
3. **Sicherheit prüfen.** Eine statische Analyse (SAST) und eine Prüfung der Abhängigkeiten laufen; ein Fund der Stufe „hoch“ stoppt die Pipeline.
4. **Signieren.** Die Pipeline signiert App und Container; nur sie hat den Schlüssel (RQ#1665).
5. **Test ausrollen.** Jeder grüne Stand geht automatisch auf die Testumgebung.
6. **Abnahme ausrollen.** Ein Tag mit einer Versionsnummer bringt den Stand auf die Abnahmeumgebung.
7. **Produktion freigeben.** Die IT des Kurierdienstes gibt eine abgenommene Version frei. Dann rollt die Pipeline das Backend aus und lädt die App in die App-Stores.

Funktionen von v2 liegen bis zur Abnahme hinter Feature-Flags (RQ#1666). So kann jede Version von v1 jederzeit ausgeliefert werden.

## Für den Betrieb

- Die Datenbank wird jede Nacht vollständig und jede Stunde über ihr Protokoll gesichert.
- Die IT des Kurierdienstes überwacht Backend und Proxy ab 5 Uhr; die Zahlen dazu stehen in den Qualitätsanforderungen, z. B. zur Verfügbarkeit (RQ#1632).
- Das Zertifikat für die Verteilung der iOS-App läuft jedes Jahr ab. Die Pipeline warnt 30 Tage vorher.
- Zugangsdaten liegen im Tresor der Pipeline, nie im Repository oder in diesem Buch.
