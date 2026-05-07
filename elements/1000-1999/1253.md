---
id: 1253
type: glossary_term
title: Verstoß
kind: business_object
definition: Eine Ordnungswidrigkeit im Straßenverkehr mit einem Fahrzeug des Kurierdienstes, etwa zu schnelles Fahren oder Falschparken, die eine Behörde schriftlich meldet.
states: [erfasst, Fahrer ermittelt, Fahrer benannt, abgeschlossen]
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/61
---
Ein Verstoß hat Kennzeichen, Tatzeit, Tatort und Art. Zu jedem Verstoß gehört mindestens ein Beleg (CX#1256). Die Behörde meldet ihn mit einem Anhörungsbogen (CX#1254), einem Verwarnungsgeld oder einem Bußgeldbescheid (CX#1255).

Ein Verstoß ist **erfasst**, sobald sein Beleg hochgeladen ist. Er ist **Fahrer ermittelt**, wenn die Buchung den Fahrer zur Tatzeit nennt (RQ#1233). Er ist **Fahrer benannt**, wenn die Bußgeldstelle den Namen hat. Er ist **abgeschlossen**, wenn das Geld bezahlt und gebucht ist. Ein Verwarnungsgeld ohne Anhörung überspringt den Zustand „Fahrer benannt“.
