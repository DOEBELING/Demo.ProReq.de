---
type: context_page
title: Umfang und Abgrenzung
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/3
---
# Umfang und Abgrenzung

Diese Seite sagt, was das Projekt liefert, was ausdrücklich nicht, und wer wofür verantwortlich ist. Einzelheiten stehen in den Anwendungsfällen und im Lasten- und Pflichtenheft.

## Was das Projekt umfasst

- Fahrzeuge buchen, reservieren und zurückgeben, mit einer Übersicht des ganzen Fuhrparks (UC#1310).
- Strafzettel als Foto erfassen, den Fahrer zur Tatzeit ermitteln und ihn der Bußgeldstelle benennen (UC#1311).
- Ab Version v2: die Tempoverstöße des Monats auswerten, die eigenen Verstöße einsehen und den „Schutzengel des Monats“ küren (UC#1312).
- Die App für iOS und Android und ihr Backend, mit Anmeldung über das Firmenkonto.
- Die Betreuung der App bis Ende 2029 (EV#1018).

## Was nicht dazugehört

- Routenplanung und die Verteilung der Sendungen auf Touren.
- Tankkarten und die Abrechnung von Kraftstoff oder Strom.
- Wartung, Werkstatt und Hauptuntersuchung der Fahrzeuge.
- Der Abzug von Bußgeldern vom Lohn. Die App übergibt nur die Belege an die Lohnbuchhaltung (CX#1603).
- Eine geschätzte Rückkehrzeit der Fahrzeuge. Ob das geht, prüft erst eine Erkundung.
- Eine öffentliche Rangliste mit Namen. Sie ist abgelehnt (CO#1060).

## Wer wofür verantwortlich ist

- **DÖBELING Projektbüro:** Konzept, Entwicklung von App und Backend, Tests, Betreuung.
- **Kurierdienst Bleifuß, Fuhrparkleitung:** fachliche Freigabe, Pflege der Fahrzeugdaten, Bearbeitung der Bußgelder.
- **Kurierdienst Bleifuß, IT:** GitLab mit Bauen, Signieren und Hochladen in die Stores, Betrieb im Rechenzentrum in Nürnberg, die Konten in den App-Stores.
- **Kurierdienst Bleifuß, Geschäftsführung und Betriebsrat:** die Betriebsvereinbarung (EV#1012).
- **Kurierdienst Bleifuß mit der Datenschutzbeauftragten:** die Datenschutz-Folgenabschätzung (CO#1063).

## Wovon der Umfang abhängt

- **Gesetze:** die Straßenverkehrs-Zulassungs-Ordnung mit der Fahrtenbuchauflage, das Ordnungswidrigkeitenrecht mit den Fristen der Anhörung, die DSGVO und das Betriebsverfassungsgesetz.
- **Teile, die andere liefern:** das Firmenkonto (CX#1601), der Push-Dienst der Mobilplattformen (CX#1602) und der Texterkennungsdienst in der EU (CX#1604).
- **Einsatz:** nur im eigenen Betrieb; die App ist kein Produkt für den Markt.
