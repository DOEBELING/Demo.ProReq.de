---
id: 2094
type: test_case
title: Kurierfahrt zum Festpreis beauftragen
preconditions: Testtag 04.05.2027, 10:20 Uhr. Das Zeitfenster 11:00 bis 11:30 Uhr ist frei. Die Strecke Fürth–Erlangen liegt in Zone 3.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: 'Testkonto „kunde-01“; Paket bis 10 kg; Kostenstelle „Zahnersatz“; Festpreis der Zone 3: 24,90 € netto.'
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2061]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
1. „kunde-01“ gibt Fürth als Abholort, Erlangen als Zielort und „Paket bis 10 kg“ an.
2. „kunde-01“ wählt das Zeitfenster 11:00 bis 11:30 Uhr.
3. „kunde-01“ beauftragt die Fahrt ohne Kostenstelle.
4. „kunde-01“ gibt „Zahnersatz“ an und beauftragt die Fahrt noch einmal.
5. „dispo-01“ öffnet die Liste der neuen Kurieraufträge.

- Erwartet: Nach Schritt 1 steht der Festpreis 24,90 € netto da. In Schritt 3 lehnt das Kundenportal den Auftrag ab und nennt die fehlende Kostenstelle. Nach Schritt 4 zeigt es Auftragsnummer, Festpreis und Zeitfenster. In Schritt 5 steht der Auftrag nach höchstens einer Minute in der Liste (RQ#2068, RQ#2069, RQ#2070, RQ#2071, RQ#2072, RQ#2073, RQ#2074, RQ#2075).
