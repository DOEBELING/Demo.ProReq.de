---
id: 2110
type: flow
title: Die Sammelrechnungen eines Monats verschicken
kind: basic
priority: 1
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2107]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/164
---
Auslöser: Am 2. Juni um 8:30 Uhr rechnet Sandra den Mai ab.

1. **Anmelden.** Sandra meldet sich mit ihrem Firmenkonto an (UC#1329).
2. **Monat wählen.** Sandra wählt den Mai 2027.
3. **Rechnungen erstellen.** Das Kundenportal erstellt je Geschäftskunde eine Sammelrechnung aus den zugestellten Kurieraufträgen (RQ#2115, RQ#2130).
4. **Auffälligkeiten sehen.** Das Kundenportal zeigt Sandra drei Rechnungen, deren Betrag mehr als doppelt so hoch ist wie im Vormonat (RQ#2116).
5. **Verschicken.** Sandra prüft die drei Rechnungen und verschickt alle Sammelrechnungen (RQ#2117).
6. **Kunden benachrichtigen.** Das Kundenportal benachrichtigt jeden Geschäftskunden per E-Mail über seine Sammelrechnung (RQ#2118, RQ#2129).
7. **Buchen.** Das Kundenportal übergibt jede Sammelrechnung genau einmal an die Finanzbuchhaltung (RQ#2119, RQ#2169). Nimmt sie eine nicht an, sieht Sandra den Grund (RQ#2170). Sandra ist vor der Mittagspause fertig.
