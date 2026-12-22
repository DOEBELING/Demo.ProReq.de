---
id: 1662
type: requirement
title: "EXIF-Daten vor dem Hochladen entfernen"
kind: constraint
statement: "Die App entfernt alle EXIF-Daten aus einem Foto, bevor sie es hochlädt."
home_topic: datenschutz
level: software
classification: stakeholder
effectivity: "<=v1"
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/41
---
Grund: EXIF-Daten können den Ort der Aufnahme enthalten, z. B. die Wohnung der Fuhrparkleiterin, wenn sie einen Brief zu Hause fotografiert. Der Belegdienst prüft beim Empfang noch einmal und verwirft Fotos mit Ortsdaten.
