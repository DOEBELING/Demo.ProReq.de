---
id: 1670
type: requirement
title: "Jedes Token wird vollständig geprüft"
kind: constraint
statement: "Das Backend prüft bei jeder Anfrage Signatur, Ablauf, Aussteller und Zielgruppe des Tokens."
home_topic: anmeldung
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {follows_from: [1684]}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
Grund: Das folgt aus der Anmeldung über OpenID Connect (ARC9#1684). Ein Token, das nur die Signatur besteht, könnte von einer anderen Anwendung des Kurierdienstes stammen.
