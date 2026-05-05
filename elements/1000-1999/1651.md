---
id: 1651
type: building_block
title: "Backend"
status: approved
links:
  realizes: [1610, 1632, 1640, 1641]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
Das Backend hält alle Daten der Fuhrpark-App und setzt die Regeln für Buchungen, Strafzettel und Auswertungen durch. Es läuft im Rechenzentrum des Kurierdienstes in Nürnberg (ARC9#1682).

**Es verbirgt:** die Datenbank, die Anbindung der Nachbarsysteme und die Rechte der Rollen. Die App sieht nur die Schnittstelle des Backends.

**Whitebox:** Das Backend ist nach Fachgebieten geschnitten: Buchung, Belege, Auswertung und Anmeldung. Grund: Die Regeln für Strafzettel und für die Auswertung ändern sich mit der Betriebsvereinbarung (RQ#1612). Sie sollen sich ändern lassen, ohne die Buchung anzufassen. Die Auswertung liest zudem nur Pseudonyme und braucht deshalb eine eigene Grenze (ARC9#1683).
