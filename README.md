# Demo: Fuhrpark-App für den Kurierdienst Bleifuß

Ein vollständiges, **fiktives** Beispielprojekt für [ProReq](https://github.com/DOEBELING/ProReq): das Konzept einer
Handy-App, die zeigt, welches Fahrzeug gerade von wem gebucht oder reserviert ist, die Strafzettel per Foto dem Fahrer
zur Tatzeit zuordnet und die Tempoverstöße des Monats fair auswertet.

**Das Buch:** <https://demo.proreq.de/> (Deutsch und Englisch)

> Alle Personen, Firmen außer dem DÖBELING Projektbüro, Produkte, Tickets und Links in diesem Repository sind
> erfunden. Ähnlichkeiten mit echten Kurierdiensten und deren Bleifüßen sind zufällig.

## Was die Demo zeigt

| Bereich | Inhalt |
|---|---|
| 1 Projektsteckbrief | Projekt in Kürze, Mission und Vision, Product Goal, Projektziele, Umfang, Meilensteine, Versionen |
| 2 Projektmanagement | Scrum, Working Agreements, Slices, Concerns (Risiken mit Bewertung, Open Points, Change Requests, Chancen), Risikomatrix, Kalender |
| 3 Kommunikationsstrategie | nach Hartleben: Bedarfsträger, Bedarfe, Motive, Zielgruppen, Positionierung, Ziele, Kernbotschaften, Maßnahmen |
| 4 Corporate Identity | Marke, Logo, Farben, Tonalität, Markenregeln |
| 5 Geschäftsprozesse | nach BABOK: Ist- und Soll-Prozesse, Geschäftsregeln, Geschäftsobjekte, Geschäftsziele |
| 6 User Journeys | nach Use-Case 3.0: Journeys, Use Cases, Flows, Anforderungen, Testfälle |
| 7 Architektur | nach arc42: Bausteine, Entscheidungen, technische Regeln, Datenschutz- und Sicherheitskonzept, CI/CD |
| 8 Lasten- und Pflichtenheft | nach VDI 2519: Systemanforderungen, Schnittstellen, Qualität, Betrieb und Abnahme |
| 9–11 | Testbericht, Umsetzung, Glossar, KI-Regeln, Marktrecherche und rechtlicher Rahmen |

Die Git-Historie erzählt, wie das Konzept von Februar bis Mai 2026 entstand: Workshops, KI-Auswertungen mit
`AI-Model`-Trailer, Freigaben im Vier-Augen-Prinzip (auch „selbst freigegeben“, D83) und der Umsetzungsstand aus dem
Code ab September 2026.

## Aufbau

Ein ProReq-Projekt aus `templates/new-project`: `project-settings.md`, `people-and-roles.md`, `schemas.json`,
`elements/` (ein Element je Datei), `context/` (Kontextseiten), `explorations/`, `locales/en/` (Übersetzung) und die
eine Workflow-Datei `.github/workflows/proreq.yml`, die den stabilen Einstieg `entry.yml@entry` von ProReq aufruft.
