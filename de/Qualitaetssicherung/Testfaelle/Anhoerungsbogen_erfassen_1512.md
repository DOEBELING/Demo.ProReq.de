---
id: 1512
type: test_case
title: Anhörungsbogen erfassen
preconditions: Kein Fall zum Kennzeichen „N-TE 107“. Eingangsdatum 17.03.2026.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: 'Testkonto „fuhrpark-01“ mit der Rolle Fuhrparkleitung; Testfoto „anhoerung-01.jpg“: „N-TE 107“, 03.03.2026, 14:37 Uhr, Fürth, 23 km/h zu schnell.'
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1350]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/75
---
1. **Anhörungsbogen hochladen.** fuhrpark-01 lädt „anhoerung-01.jpg“ hoch (RQ#1435, RQ#1436).
   - Erwartet: Die App zeigt die vier Angaben des Testfotos.
2. **Fall speichern.** fuhrpark-01 prüft die Angaben und speichert den Fall (RQ#1437, RQ#1438).
   - Erwartet: Die App legt den Fall an und zeigt die Frist 24.03.2026.
3. **Beleg vergleichen.** Der Tester lädt den Beleg herunter und vergleicht ihn mit dem Testfoto (RQ#1439, RQ#1662).
   - Erwartet: Der Fall hat das Foto als Beleg. Das Bild ist Pixel für Pixel gleich dem Testfoto, und der Beleg enthält keine EXIF-Daten.
