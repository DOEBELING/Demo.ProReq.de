---
id: 1611
type: requirement
title: "Buchungsdaten nur für festgelegte Zwecke"
kind: constraint
statement: "Die Fuhrpark-App muss Buchungsdaten nur zur Fahrzeugvergabe, zur Ermittlung des Fahrers bei einem Verstoß und zur vereinbarten Monatsauswertung verarbeiten."
description: "Zweckbindung nach Art. 5 Abs. 1 lit. b DSGVO; die Zwecke stehen im Verzeichnis der Verarbeitungstätigkeiten des Kurierdienstes. Folge für die Architektur: Es gibt keine freie Abfrage über Buchungen, etwa „Wo war Dennis am Dienstag?“. Jede Abfrage im Backend gehört zu einem der drei Zwecke."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/27
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/41
---
