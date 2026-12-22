---
id: 1618
type: requirement
title: Buchungen zwei Jahre nach ihrem Ende löschen
kind: constraint
statement: "Die Fuhrpark-App muss eine Buchung zwei Jahre nach ihrem Ende löschen."
description: "Vorschlag für das Löschkonzept des Kurierdienstes, noch nicht bestätigt. Grund für zwei Jahre: Ein Verstoß verjährt im Straßenverkehr nach § 33 Abs. 3 OWiG spätestens nach zwei Jahren. Bis dahin braucht die Fuhrparkleitung die Buchung für die Fahrerermittlung. Folge für die Architektur: Der Buchungsdienst braucht einen nächtlichen Lauf zum Löschen."
level: system
classification: stakeholder
effectivity: "<=v2"
status: draft
implementation:
  status: not_implemented
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/42
---
