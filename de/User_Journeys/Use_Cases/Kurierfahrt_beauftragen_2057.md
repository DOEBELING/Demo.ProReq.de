---
id: 2057
type: use_case
title: Kurierfahrt beauftragen
primary_actor: 2047
goal: Aylin hat eine Kurierfahrt zum Festpreis beauftragt und kennt das Zeitfenster der Abholung.
narrative_level: essential_outline
effectivity: ">=v2"
status: draft
process_steps:
  2208: [1, 2]
links:
  includes: [2060]
  supporting_actor: [1302]
  fulfils: [2032, 2034, 2040]
  supports_goal: [2042]
  assumes: [2050]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
Der Geschäftskunde gibt Strecke und Größe der Sendung an und sieht sofort den Festpreis. Er wählt ein Zeitfenster und beauftragt die Fahrt. Bis zur Abholung kann er sie stornieren.
