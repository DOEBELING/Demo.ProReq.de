---
id: 1201
type: use_case
title: Fahrzeugvergabe per Telefon und Excel
kind: as_is
primary_actor: 1301
goal: Jede Tour bekommt ein Fahrzeug, und die Disposition weiß, wer es hat.
trigger: Für die nächste Tour wird ein Fahrzeug gebraucht.
success: Die Tour ist gefahren, und die Excel-Liste nennt meistens, wer das Fahrzeug hatte.
status: specified
links:
  supporting_actor: [1302]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/18
---
Wer ein Fahrzeug braucht, ruft die Disposition an. Sie sucht in einer Excel-Liste ein freies Fahrzeug und trägt Ausgabe und Rückgabe von Hand ein. Die Fuhrpark-App ändert diesen Ablauf in der Fahrzeugvergabe mit der App (UC#1202).
