---
id: 1202
type: use_case
title: Fahrzeugvergabe mit der App
kind: to_be
primary_actor: 1301
trigger: Eine Fahrerin oder ein Fahrer braucht für die nächste Tour ein Fahrzeug.
goal: Jede Tour startet mit einem gebuchten Fahrzeug, und niemand sucht mehr nach Schlüsseln.
success: Das Fahrzeug steht wieder bereit, und die Buchung zeigt lückenlos, wer es hatte.
status: specified
links:
  ordered_children: [1320, 1322, 1321, 1323]
  supporting_actor: [1302]
  supports_goal: [1224]
  assumes: [1620]
  replaces: [1201]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Fahrerinnen und Fahrer suchen und buchen ihr Fahrzeug selbst in der Fuhrpark-App. Die Disposition sieht jederzeit, wer welches Fahrzeug gebucht oder reserviert hat, und muss dafür niemanden anrufen.

Heute lässt die Fuhrpark-App eine Reservierung nur für denselben Tag zu. Über die Reservierung am Vortag entscheidet Petra Wendel im Januar 2027 (CO#1062).

Jeder Schlüssel hat einen festen, nummerierten Haken. Das alte Schlüsselbrett mit Zettel bleibt nach dem Start drei Monate als Rückfallebene (siehe Veränderung und Übergang).
