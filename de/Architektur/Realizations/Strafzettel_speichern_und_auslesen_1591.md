---
id: 1591
type: realization
title: Strafzettel speichern und auslesen
trigger: Die Fuhrparkleitung hat einen Strafzettel fotografiert (FL#1350 Schritt 2).
goal: Das Foto verlässt das Smartphone nur ohne EXIF-Daten, und der Fall lässt sich auch dann anlegen, wenn die Texterkennung ausfällt.
success: Der Fall ist mit Foto, Angaben und Frist gespeichert.
status: specified
links:
  belongs_to: [1324]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/101
---
So arbeiten die Bausteine der Software zusammen, nachdem jemand einen Strafzettel fotografiert hat. Ein Dienst außerhalb der App liest die Angaben aus dem Foto.
