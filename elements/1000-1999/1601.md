---
id: 1601
type: external_system
title: "Firmenkonto"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
Der Verzeichnisdienst des Kurierdienstes verwaltet die Firmenkonten aller Beschäftigten und meldet sie über OpenID Connect an.

- **Die Fuhrpark-App erhält:** die Bestätigung der Anmeldung mit Name, Personalnummer und Rolle (Fahrer, Disposition, Fuhrparkleitung, Buchhaltung).
- **Die Fuhrpark-App sendet:** nur die Anfrage zur Anmeldung; sie schreibt nichts in den Verzeichnisdienst.
- **Verantwortlich:** die IT des Kurierdienstes, Felix Rademacher (PE#1111).

Wie die Anmeldung gebaut ist, sagt die Entscheidung für OpenID Connect (ARC9#1684).
