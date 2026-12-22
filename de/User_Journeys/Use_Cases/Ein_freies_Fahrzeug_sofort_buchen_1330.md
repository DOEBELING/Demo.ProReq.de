---
id: 1330
type: flow
title: Ein freies Fahrzeug sofort buchen
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/23
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/booking/BookingScreen.kt#L42
links:
  belongs_to: [1320]
  fulfils: [1130]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
Auslöser: Lena kommt am Dienstag um 6:40 Uhr ins Depot Nürnberg. Ihre Tour nach Fürth beginnt um 7:00 Uhr.

1. **Anmelden.** Lena meldet sich mit ihrem Firmenkonto an (UC#1329).
2. **Freie Fahrzeuge sehen.** Die Fuhrpark-App zeigt Lena alle Fahrzeuge, die jetzt frei sind, mit Kennzeichen und interner Nummer (RQ#1400).
3. **Fahrzeug wählen.** Lena wählt den Sprinter 7 mit dem Kennzeichen „N-BF 412“ (RQ#1406).
4. **Ende angeben.** Lena gibt 17:00 Uhr als Ende ihrer Fahrt an (RQ#1401, RQ#1230).
5. **Zweck angeben.** Lena lässt den Zweck auf „Dienstfahrt“ stehen; eine Privatfahrt müsste sie eigens wählen (RQ#1404, RQ#1240).
6. **Führerschein prüfen.** Die Fuhrpark-App prüft, ob Lenas Führerscheinkontrolle höchstens sechs Monate alt ist (RQ#1231).
7. **Buchung speichern.** Die Fuhrpark-App bucht den Sprinter 7 für Lena bis 17:00 Uhr (RQ#1402, RQ#1405, RQ#1630, RQ#1922).
8. **Haken zeigen.** Die Fuhrpark-App zeigt Lena den Haken 12 am Schlüsselbrett, an dem der Schlüssel hängt (RQ#1403).
9. **Fahrzeug übernehmen.** Lena nimmt den Schlüssel und übernimmt den Sprinter 7 in der App (RQ#1407). Sie fährt um 6:52 Uhr los, ohne jemanden angerufen zu haben.
