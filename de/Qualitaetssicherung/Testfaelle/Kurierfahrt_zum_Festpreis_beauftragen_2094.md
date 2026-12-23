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
1. **Fahrt beschreiben.** „kunde-01“ gibt Fürth als Abholort, Erlangen als Zielort und „Paket bis 10 kg“ an (RQ#2068, RQ#2069, RQ#2070).
   - Erwartet: Der Festpreis 24,90 € netto steht da.
2. **Zeitfenster wählen.** „kunde-01“ wählt das Zeitfenster 11:00 bis 11:30 Uhr (RQ#2071).
3. **Ohne Kostenstelle beauftragen.** „kunde-01“ beauftragt die Fahrt ohne Kostenstelle (RQ#2072).
   - Erwartet: Das Kundenportal lehnt den Auftrag ab und nennt die fehlende Kostenstelle.
4. **Mit Kostenstelle beauftragen.** „kunde-01“ gibt „Zahnersatz“ an und beauftragt die Fahrt noch einmal (RQ#2073, RQ#2074).
   - Erwartet: Das Kundenportal zeigt Auftragsnummer, Festpreis und Zeitfenster.
5. **Neue Aufträge öffnen.** „dispo-01“ öffnet die Liste der neuen Kurieraufträge (RQ#2075).
   - Erwartet: Der Auftrag steht nach höchstens einer Minute in der Liste.
