---
id: 1653
type: building_block
title: "Belegdienst"
status: approved
links:
  belongs_to: [1651]
  realizes: [1435, 1436, 1437, 1438, 1439, 1440, 1441, 1442, 1444, 1446, 1447, 1448, 1450, 1451, 1455, 1456, 1457, 1459, 1460, 1616, 1638, 1639]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/58
---
Der Belegdienst nimmt Fotos von Strafzetteln an, lässt sie vom Texterkennungsdienst lesen (CX#1604) und überwacht die Fristen. Er erzeugt die Monatsliste für die Lohnbuchhaltung (CX#1603).

**Er verbirgt:** die Ablage der Fotos, ihre Verschlüsselung und ihre Löschung nach Ablauf der Frist.

Den Fahrer zur Tatzeit fragt er beim Buchungsdienst ab (ARC5#1652). Er speichert nur das Ergebnis, nicht die Buchung.
