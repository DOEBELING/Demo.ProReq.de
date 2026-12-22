---
type: context_page
title: Produkte, Versionen und Plattformen
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/34
---
# Produkte, Versionen und Plattformen

Die Seite nennt die konkrete Technik der Lösung. Vorgaben des Kunden stehen in Kapitel 5 und werden hier nur verlinkt; die genauen Versionen der Bibliotheken stehen in den Lock-Dateien des Repositorys.

| Teil | Technik | Version | Lizenz und Vertrag |
|---|---|---|---|
| App (ARC5#1650) | Kotlin Multiplatform mit gemeinsamer Logik; Oberfläche je Plattform (ARC9#1680) | stabile Version, festgelegt in der Lock-Datei | Open Source |
| Mobile Betriebssysteme | iOS und Android | ab 17 und ab 12 (RQ#1613, RQ#1614) | Geräte des Kurierdienstes |
| Backend (ARC5#1651) | Kotlin auf der Java-Laufzeit mit Langzeitpflege, als Container auf Basis eines schlanken Linux-Images | jede Version mit Sicherheitsupdates | Open Source |
| Datenbank | relationale Open-Source-Datenbank | 16 | Open Source |
| Dateiablage | verschlüsselte Ablage der Container-Plattform | Stand der Plattform | Plattform des Kurierdienstes |
| Anmeldung | Verzeichnisdienst des Kurierdienstes mit OpenID Connect (ARC9#1684) | Stand der IT | Lizenz des Kurierdienstes |
| Texterkennung | Dienst eines Anbieters mit Rechenzentrum in der EU (ARC9#1681) | Schnittstelle Version 3 | Abrechnung je Seite, etwa 40 Seiten im Monat; Vertrag zur Auftragsverarbeitung des Kurierdienstes |
| Pipeline | GitLab des Kurierdienstes (RQ#1615) | Stand der IT | Lizenz des Kurierdienstes |
| Verteilung der App | Verteilung der App-Stores für Firmen | – | Konten des Kurierdienstes |

## Mengen

- 38 Fahrzeuge, 52 Fahrerinnen und Fahrer, drei Personen in der Disposition, dazu Fuhrparkleitung und Buchhaltung.
- Etwa 40 Strafzettel im Monat und bis zu 30 Buchungen in der halben Stunde vor 7 Uhr.
- Zwei Server der Container-Plattform für das Backend; Test und Abnahme teilen sich einen dritten.

- Relationale Datenbank ab Version 16 (RQ#1946)
- Backend als Container mit Langzeitpflege (RQ#1947)
- Zwei Server für den Betrieb, ein dritter für Test (RQ#1948)
- Verteilung über die App-Stores für Firmen (RQ#1949)
- Texterkennung Schnittstelle Version 3 (RQ#1950)
