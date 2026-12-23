---
id: 1320
type: use_case
title: Fahrzeug buchen
primary_actor: 1301
goal: Lena hat für ihre Tour ein freies Fahrzeug gebucht und hält den Schlüssel in der Hand.
narrative_level: essential_outline
effectivity: "<=v1"
status: specified
process_steps:
  1202: [1, 2, 4]
links:
  includes: [1329]
  supporting_actor: [1302, 1602]
  fulfils: [1130, 1211]
  supports_goal: [1160]
  assumes: [1620, 1621, 1622]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Die Fahrerin oder der Fahrer bucht im Depot ein freies Fahrzeug für die Tour und übernimmt es. Die App zeigt, an welchem Haken der Schlüssel hängt. Niemand muss dafür die Disposition anrufen.
