---
id: 1934
type: requirement
title: Strafzettel-Foto an die Texterkennung übergeben
statement: Die App muss das Foto eines Strafzettels an den Texterkennungsdienst in der EU senden und Kennzeichen, Tatzeit, Tatort, Aktenzeichen, Betrag und Frist aus der Antwort übernehmen.
home_topic: app-erfassen
level: system
classification: stakeholder
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1350]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/151
---
Schnittstelle zum Texterkennungsdienst (CX#1604, ARC9#1681). Der Dienst speichert das Foto nicht. Bis zur Antwort darf das Foto die Plattform des Kurierdienstes nicht anders verlassen (RQ#1610).
