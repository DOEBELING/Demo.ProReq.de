---
type: context_page
title: Anlass, Ziel und Umfang der Fuhrpark-App
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
# Anlass, Ziel und Umfang der Fuhrpark-App

Der Kurierdienst Bleifuß vergibt seine 38 Fahrzeuge heute über eine Excel-Datei, ein Schlüsselbrett und viele Anrufe. Strafzettel erreichen den richtigen Fahrer zu spät (CO#1210), und Fahrzeuge stehen, während andere suchen (CO#1211). Zweimal im Jahr 2025 wurde die Frist eines Anhörungsbogens knapp, und eine Fahrtenbuchauflage drohte.

## Ziel

Die Fuhrpark-App übernimmt drei Aufgaben:

1. Sie zeigt, welches Fahrzeug wer gerade gebucht oder reserviert hat.
2. Sie findet zu einem Strafzettel den Fahrer zur Tatzeit und hilft, ihn der Bußgeldstelle zu benennen.
3. Ab v2 wertet sie die Tempoverstöße eines Monats aus, so wie es die Betriebsvereinbarung erlaubt (RQ#1612).

Wofür das gut ist, sagen das Produktziel und die Geschäftsziele:

```{elements}
:type: goal:product_goal, goal:business_goal
```

## Umfang im Detail

| Bereich | Enthalten | Nicht enthalten, mit Grund |
|---|---|---|
| Funktionen | Fahrzeugvergabe mit Buchung, Reservierung für denselben Tag, Rückgabe und Übersicht; Strafzettel mit Foto, Fahrerermittlung, Fahrerbenennung und Monatsliste für die Lohnbuchhaltung; ab v2 die Monatsauswertung und die Reservierung für den nächsten Tag | geschätzte Rückkehrzeit der Fahrzeuge: erst eine Erprobung, Entscheidung 2027 (EV#2024); Tourenplanung: bleibt im eigenen System des Kurierdienstes; Reservierung für mehr als einen Tag im Voraus: hat niemand beantragt; Schlüsselbox mit Code: hat der Kurierdienst nicht (CX#1764) |
| Standorte | das Depot in Nürnberg | weitere Standorte: es gibt keine |
| Nutzergruppen | Kurierfahrer:innen, Disposition, Fuhrparkleitung, Buchhaltung | Kunden des Kurierdienstes: Sie sehen die App nie |
| Bestehende Systeme | Firmenkonto und Lohnbuchhaltung werden angebunden; die Excel-Datei wird abgelöst; das Schlüsselbrett bleibt, die App nennt den Haken | Tankkarten und Werkstattrechnungen: bleiben in der Buchhaltung |

## Wofür dieses Lastenheft gilt

Das Lastenheft ist die Grundlage des Auftrags an die Agentur Rautenfink Digital für v1 und v2. Die Fuhrparkleitung hat es am 7. Mai 2026 abgenommen (EV#1031), die Geschäftsführung am 12. Mai 2026 freigegeben (EV#1032). Dieser freigegebene Stand ist die Grundlage des Vertrags; Änderungen daran laufen als Änderungsantrag.