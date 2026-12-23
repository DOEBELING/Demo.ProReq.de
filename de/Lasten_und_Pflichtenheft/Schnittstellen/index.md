---
type: context_page
title: Schnittstellen zu Systemen außerhalb der App
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/151
---
# Schnittstellen zu Systemen außerhalb der App

Die Fuhrpark-App tauscht mit vier Systemen außerhalb des Produkts Daten aus, das Kundenportal mit einem. Die Systeme selbst stehen in der Architektur (Kapitel 3 und 5 von arc42); hier steht für jede Schnittstelle, was sie leisten muss.

| System | Richtung | Was fließt |
|---|---|---|
| Firmenkonto (CX#1601) | App holt | Anmeldung, Kennung, Name und Rolle der Person |
| Push-Dienst der Mobilplattformen (CX#1602) | App sendet | Hinweise mit internen Nummern, nie mit Namen |
| Lohnbuchhaltung (CX#1603) | App sendet | einmal im Monat die Liste der bezahlten Bußgelder |
| Texterkennungsdienst (CX#1604) | App sendet und holt | Foto eines Strafzettels hin, Aktenzeichen, Tatzeit und Kennzeichen zurück |
| Finanzbuchhaltung (CX#2102) | Kundenportal sendet | jede versendete Sammelrechnung mit Kundennummer, Betrag und Fälligkeit |

- Anmeldung am Firmenkonto (RQ#1931)
- Nicht zugestellten Push-Hinweis wiederholen (RQ#1932)
- Monatsliste an die Lohnbuchhaltung übergeben (RQ#1933)
- Strafzettel-Foto an die Texterkennung übergeben (RQ#1934)
- Sammelrechnungen an die Finanzbuchhaltung übergeben (RQ#2119)
- Jede Sammelrechnung nur einmal übergeben (RQ#2169)
- Gescheiterte Übergabe melden (RQ#2170)
- Treuebonus als Gutschrift übergeben (RQ#2143)
