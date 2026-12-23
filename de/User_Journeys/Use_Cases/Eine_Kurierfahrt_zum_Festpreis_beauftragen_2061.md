---
id: 2061
type: flow
title: Eine Kurierfahrt zum Festpreis beauftragen
kind: basic
priority: 1
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2057]
  fulfils: [2032]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
Auslöser: Am Dienstag um 10:20 Uhr ist im Dentallabor Wackelzahn eine Krone fertig. Die Praxis in Erlangen braucht sie vor 13:00 Uhr.

1. **Anmelden.** Aylin meldet sich im Kundenportal an (UC#2060).
2. **Strecke angeben.** Aylin gibt das Labor in Fürth als Abholort und die Praxis in Erlangen als Zielort an (RQ#2068).
3. **Größe wählen.** Aylin wählt „Paket bis 10 kg“ (RQ#2069).
4. **Festpreis sehen.** Das Kundenportal zeigt den Festpreis von 24,90 € netto (RQ#2070, RQ#2051).
5. **Zeitfenster wählen.** Aylin wählt die Abholung zwischen 11:00 und 11:30 Uhr (RQ#2071).
6. **Kostenstelle angeben.** Aylin gibt die Kostenstelle „Zahnersatz“ an (RQ#2072, RQ#2054).
7. **Beauftragen.** Aylin beauftragt die Kurierfahrt (RQ#2073).
8. **Bestätigung erhalten.** Das Kundenportal bestätigt Aylin den Kurierauftrag mit Festpreis und Zeitfenster (RQ#2074, RQ#2052).
9. **Disposition informieren.** Das Kundenportal zeigt den neuen Kurierauftrag der Disposition (RQ#2075). Aylin packt die Krone ein und arbeitet weiter.

Übergreifende Anforderungen: RQ#2093, RQ#2139.
