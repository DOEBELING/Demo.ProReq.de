---
type: context_page
title: Markt- und Wettbewerbsrecherche
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/22
---
„Gibt es so eine App nicht schon?“ Das war die erste Frage der Geschäftsführung im Kick-off. Diese Seite zeigt die Antwort: welche Arten von Lösungen es gibt, wie fünf Produkte abschneiden und warum der Kurierdienst trotzdem baut. Das Projektteam hat die Recherche im Februar 2026 gemacht und am 5. März 2026 mit Fuhrparkleitung und Geschäftsführung besprochen (EV#1024).

**Hinweis:** Alle Produktnamen auf dieser Seite sind erfunden. Ähnlichkeiten mit echten Produkten sind Zufall.

## Was der Kurierdienst braucht

Die Recherche hat jedes Produkt an den drei Zielen des Projekts gemessen:

1. Sehen, wer welches Fahrzeug gerade gebucht oder reserviert hat.
2. Tempoverstöße im Monat auswerten, ohne jemanden an den Pranger zu stellen.
3. Strafzettel als Foto erfassen und den Fahrer zur Tatzeit aus der Buchung finden.

Dazu kommen zwei Randbedingungen des Kurierdienstes: Die Daten liegen im eigenen Rechenzentrum in Nürnberg, und die App wird über das eigene GitLab gebaut und ausgeliefert.

## Arten von Lösungen

| Art | Typisch für | Stärke | Schwäche für den Kurierdienst |
|---|---|---|---|
| Große Fuhrpark-Suiten | Firmen ab etwa 200 Fahrzeugen | alles in einem: Leasing, Wartung, Tankkarten, Schäden | teuer, viele Funktionen ohne Nutzen, Daten in der Cloud des Anbieters |
| Schlüsselbox-Systeme | Autohäuser, Fahrzeugpools | der Schlüssel ist sicher, jede Entnahme ist gespeichert | kein Strafzettel, keine Reservierung, teure Hardware im Depot |
| Tabellenkalkulation | kleine Firmen, auch der Kurierdienst heute | billig, jeder kann sie | Lücken, Versionen wie `Fuhrpark_FINAL_v7.xlsx`, kein Zugriff unterwegs |
| Telematik | Speditionen, Lieferflotten | misst Ort und Tempo automatisch | überwacht laufend; ohne Betriebsvereinbarung kaum einführbar |

## Fünf Produkte im Vergleich

| Produkt (erfunden) | Art | Buchung und Reservierung | Strafzettel hochladen | Fahrer zur Tatzeit | Rangliste | Datenschutz | Preis für 38 Fahrzeuge |
|---|---|---|---|---|---|---|---|
| FlottenFuchs | Fuhrpark-Suite | ja | ja, als PDF, kein Foto | ja, aus dem Fahrtenbuch | nein | Cloud in der EU, Daten beim Anbieter | etwa 9 € je Fahrzeug und Monat |
| Fuhrwerk 360 | Fuhrpark-Suite | ja | ja, mit Texterkennung | ja, aus der Buchung | ja, öffentlich für alle, nicht abschaltbar | Cloud außerhalb der EU möglich | etwa 14 € je Fahrzeug und Monat plus Einrichtung |
| Schlüsselmeister 3000 | Schlüsselbox | nur Entnahme, keine Reservierung | nein | ja, aus der Entnahme des Schlüssels | nein | Daten in der Box im Depot | etwa 11.000 € einmalig plus Wartung |
| TelemaTrack | Telematik | nein | nein | ja, aus der Fahrerkarte | ja, mit Fahrstil-Punkten | laufende Ortung, DSFA zwingend | Box je Fahrzeug plus etwa 20 € im Monat |
| PoolPilot | Buchungs-App | ja | nein | nein | nein | Cloud in der EU | etwa 4 € je Person und Monat |

Die Preise sind Listenpreise vom Februar 2026, gerundet.

## Was die Recherche zeigt

- **Kein Produkt erfüllt alle drei Ziele.** Fuhrwerk 360 kommt am nächsten, zeigt die Rangliste aber allen Beschäftigten mit Namen. Genau das lehnen Betriebsrat und Datenschutz ab (siehe „Rechtlicher Rahmen“).
- **Die Suiten sind zu groß.** Leasing, Tankkarten und Wartung macht der Kurierdienst bereits mit seiner Werkstatt. Er würde für Funktionen zahlen, die niemand nutzt.
- **Die Randbedingungen schließen die Cloud-Produkte aus.** Keines davon läuft im Rechenzentrum des Kurierdienstes oder lässt sich über sein GitLab ausliefern.
- **Telematik ist eine andere Frage.** Sie misst Tempo automatisch, überwacht aber jede Fahrt. Das Projekt prüft sie getrennt als Erkundung für später; für das Release v1 ist sie keine Lösung.
- **Die Schlüsselbox löst das falsche Problem.** Schlüssel gehen im Depot nicht verloren; sie sind nur keinem Namen zugeordnet. Eine Buchung in der App leistet das ohne neue Hardware.

## Ergebnis: bauen statt kaufen

Am 5. März 2026 haben Geschäftsführung und Fuhrparkleitung entschieden, die Fuhrpark-App bauen zu lassen. Die Gründe:

1. Nur eine eigene App kann die Einigung mit dem Betriebsrat genau umsetzen: die Rangliste nur für die Fuhrparkleitung, der Teamwert für alle, der Schutzengel mit Opt-in.
2. Die Daten bleiben im eigenen Rechenzentrum, und die Auslieferung läuft über das eigene GitLab.
3. Bei 38 Fahrzeugen kostet die nächstbeste Suite über fünf Jahre etwa so viel wie Bau und Betrieb der eigenen App. Die eigene App gehört danach dem Kurierdienst.
4. Das Foto vom Strafzettel aus dem Handschuhfach ist der Alltag des Kurierdienstes; kein Produkt kann es.

Der Preis der Entscheidung: Der Kurierdienst trägt Wartung und Weiterentwicklung selbst. Die Geschäftsführung hat das bewusst in Kauf genommen. Die Datei `Fuhrpark_FINAL_v7.xlsx` bekommt nach Jahren treuer Dienste eine ehrenvolle Entlassung.
