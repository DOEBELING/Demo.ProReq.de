---
id: 1931
type: requirement
title: Anmeldung am Firmenkonto
statement: Die App muss die Anmeldung über OpenID Connect am Verzeichnisdienst des Kurierdienstes ausführen und nur Kennung, Name und Rolle der Person aus dem Token lesen.
home_topic: app-konto
level: system
classification: stakeholder
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1380]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/151
---
Schnittstelle zum Firmenkonto (CX#1601). Die App speichert kein Passwort. Welche Angaben sie liest, steht in der Betriebsvereinbarung (RQ#1611).
