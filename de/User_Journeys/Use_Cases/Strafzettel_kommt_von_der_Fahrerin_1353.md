---
id: 1353
type: flow
title: Strafzettel kommt von der Fahrerin
kind: alternate
priority: 1
effectivity: "<=v1"
status: pre_approved
implementation:
  status: implemented
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/66
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/documents/DriverTicketPhoto.kt#L22
links:
  belongs_to: [1324]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/37
---
Zweigt ab in Schritt 2 des Basic Flows „Anhörungsbogen fotografieren und erfassen“ (FL#1350), wenn Lena ein Verwarnungsgeld hinter dem Scheibenwischer findet.

1. **Zettel fotografieren.** Lena fotografiert das Verwarnungsgeld und schickt es an die Fuhrparkleitung (RQ#1443, RQ#1662).
2. **Eingang sehen.** Die Fuhrpark-App legt das Foto in Petras Eingang und nennt Lena als Absenderin (RQ#1444).
3. **Foto übernehmen.** Petra öffnet das Foto aus ihrem Eingang.

Weiter mit Schritt 3 des Basic Flows. Das Handschuhfach bleibt frei für Handschuhe.
