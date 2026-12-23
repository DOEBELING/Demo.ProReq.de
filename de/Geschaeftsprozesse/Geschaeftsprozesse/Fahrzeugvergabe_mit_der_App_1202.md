---
id: 1202
type: use_case
title: Fahrzeugvergabe mit der App
kind: to_be
primary_actor: 1301
goal: Jede Tour startet mit einem gebuchten Fahrzeug, und niemand sucht mehr nach Schlüsseln.
trigger: Eine Fahrerin oder ein Fahrer braucht für die nächste Tour ein Fahrzeug.
success: Das Fahrzeug steht wieder bereit, und die Buchung zeigt lückenlos, wer es hatte.
status: specified
links:
  supporting_actor: [1302]
  assumes: [1620]
  ordered_children: [1320, 1322, 1321, 1323]
  replaces: [1201]
  supports_goal: [1224]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Fahrer:innen suchen und buchen ihr Fahrzeug selbst in der Fuhrpark-App. Die Disposition sieht jederzeit, wer welches Fahrzeug gebucht oder reserviert hat, und muss dafür niemanden anrufen.

Jeder Schlüssel hat einen festen, nummerierten Haken. Das alte Schlüsselbrett mit Zettel bleibt nach dem Start drei Monate als Rückfallebene (siehe Veränderung und Übergang).
