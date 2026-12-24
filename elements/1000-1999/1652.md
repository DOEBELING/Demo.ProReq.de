---
id: 1652
type: building_block
title: "Buchungsdienst"
status: approved
links:
  belongs_to: [1651]
  realizes: [1400, 1401, 1402, 1404, 1405, 1408, 1409, 1410, 1411, 1413, 1414, 1415, 1416, 1417, 1418, 1419, 1420, 1421, 1422, 1423, 1424, 1425, 1426, 1427, 1428, 1429, 1431, 1432, 1445, 1449, 1458, 1630, 1631]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
Der Buchungsdienst verwaltet Fahrzeuge, Buchungen, Reservierungen und Rückgaben. Er beantwortet die Frage „Wer hatte das Fahrzeug zu dieser Zeit?“ für den Belegdienst (ARC5#1653).

**Er verbirgt:** wie Buchungen ohne Netz nachträglich eingespielt und Konflikte gelöst werden (ARC9#1685).

Er ist der einzige Baustein, der eine Buchung einem Namen zuordnet. Der Auswertungsdienst bekommt von ihm nur Pseudonyme (RQ#1669).
