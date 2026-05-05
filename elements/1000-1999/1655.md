---
id: 1655
type: building_block
title: "Anmeldung"
status: approved
links:
  belongs_to: [1651]
  realizes: [1476, 1478, 1617, 1636, 1637]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
Die Anmeldung prüft die Tokens des Firmenkontos (CX#1601) und leitet daraus die Rolle einer Person in der Fuhrpark-App ab.

**Sie verbirgt:** das Protokoll OpenID Connect und die Zuordnung der Gruppen des Verzeichnisdienstes zu den Rollen der App (ARC9#1684).

Die anderen Dienste des Backends bekommen nur die geprüfte Person und ihre Rolle.
