---
id: 2048
type: glossary_term
title: Kurierauftrag
kind: business_object
definition: Die Bestellung eines Geschäftskunden, eine Sendung zu einem Festpreis von einem Ort zu einem anderen zu bringen.
states: [beauftragt, abgeholt, zugestellt, nicht zugestellt, storniert]
status: draft
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
Ein Kurierauftrag nennt Abholort, Zielort, Größe der Sendung, Zeitfenster, Kostenstelle und Festpreis. Er gehört zu genau einer Sendung (CX#2049).

Er ist **beauftragt**, bis die Fahrerin die Sendung übernimmt. Dann ist er **abgeholt**. Mit der Unterschrift des Empfängers ist er **zugestellt**. Nimmt niemand die Sendung an, ist er **nicht zugestellt**. Bis zur Abholung kann der Geschäftskunde ihn **stornieren**.
