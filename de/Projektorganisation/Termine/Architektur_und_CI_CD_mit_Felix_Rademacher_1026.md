---
id: 1026
type: event
title: Architektur und CI/CD mit Felix Rademacher
kind: event
subkind: remote_meeting
date: '2026-03-19'
status: pre_approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/22
---
**Agenda**

- Wo läuft das Backend?
- Wie kommt die App in die Stores?
- Anmeldung der Mitarbeiter

**Ergebnis**

- Felix Rademacher (PE#1111) besteht auf dem GitLab des Kurierdienstes: Bauen, Testen, Signieren und das Hochladen in die Stores laufen dort.
- Das Backend (ARC5#1651) läuft im EU-Rechenzentrum des Kurierdienstes in Nürnberg.
- Alle melden sich mit dem Firmenkonto an (CX#1601).
- Eine gemeinsame Codebasis bedient iOS und Android. Damit ist die Frage nach den Plattformen beantwortet (CO#1056).
- Die Texterkennung der Strafzettel läuft bei einem Dienst in der EU (CX#1604).
