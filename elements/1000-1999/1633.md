---
id: 1633
type: requirement
title: "Eigene Buchung ohne Netz anzeigen"
kind: quality
statement: "Wenn das Smartphone kein Netz hat, muss die Fuhrpark-App eine eigene Buchung mit Kennzeichen und Nummer des Hakens am Schlüsselbrett anzeigen."
description: "Szenario des Ausfalls. In der Tiefgarage des Depots gibt es kein Mobilnetz. Die App zeigt so nur Buchungen, die in den nächsten zwölf Stunden beginnen oder gerade laufen. Nachweis: Test im Flugmodus auf beiden Plattformen."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/44
links: {assumes: [1620]}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/38
---
