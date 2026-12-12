---
id: 1650
type: building_block
title: "Fuhrpark-App (mobil)"
status: approved
links:
  realizes: [1403, 1406, 1407, 1412, 1430, 1443, 1613, 1614, 1633, 1634, 1635]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/34
---
Die App auf den Firmen-Smartphones zeigt alle Bildschirme der Fuhrpark-App und spricht nur mit dem Backend (ARC5#1651).

**Verantwortung:**

- Sie zeigt Übersicht, Buchung, Reservierung, Rückgabe und das Hochladen von Strafzetteln.
- Sie hält die eigenen Buchungen mit der Nummer des Hakens am Schlüsselbrett für die Zeit ohne Netz (ARC9#1685).
- Sie nimmt Fotos auf und entfernt deren EXIF-Daten vor dem Hochladen (RQ#1662).

**Sie verbirgt:** die Unterschiede zwischen iOS und Android. Eine Codebasis dient beiden Plattformen (ARC9#1680).
