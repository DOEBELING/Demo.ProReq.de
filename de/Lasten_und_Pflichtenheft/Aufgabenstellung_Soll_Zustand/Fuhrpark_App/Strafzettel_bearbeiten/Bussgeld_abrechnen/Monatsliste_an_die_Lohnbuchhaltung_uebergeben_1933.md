---
id: 1933
type: requirement
title: Monatsliste an die Lohnbuchhaltung übergeben
statement: Die App muss einmal im Monat eine CSV-Datei mit Aktenzeichen, Fahrzeug, Betrag und Kostenstelle jedes bezahlten Bußgelds für die Lohnbuchhaltung bereitstellen.
home_topic: app-bussgeld
level: system
classification: stakeholder
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1361]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/151
---
Schnittstelle zur Lohnbuchhaltung (CX#1603). Die App liest nichts zurück. Ein Bußgeld einer Privatfahrt trägt zusätzlich den Vermerk „Abzug“ (RQ#1459).
