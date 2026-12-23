---
type: context_page
title: Umfang und Abgrenzung
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/3
---
# Umfang und Abgrenzung

Diese Seite sagt, was das Projekt liefert, was ausdrücklich nicht, und wer wofür verantwortlich ist. Einzelheiten stehen in den Anwendungsfällen und im Lasten- und Pflichtenheft.

## Was das Projekt umfasst

- Fahrzeuge buchen, reservieren und zurückgeben, mit einer Übersicht des ganzen Fuhrparks (UJ#1310).
- Strafzettel als Foto erfassen, den Fahrer zur Tatzeit ermitteln und ihn der Bußgeldstelle benennen (UJ#1311).
- Ab Version v2: die Tempoverstöße des Monats auswerten, die eigenen Verstöße einsehen und den „Schutzengel des Monats“ küren (UJ#1312).
- Die App für iOS und Android und ihr Backend, mit Anmeldung über das Firmenkonto.
- Die Betreuung der App bis Ende 2029 (EV#1018).
- Ab April 2027 ein Kundenportal im Browser: Geschäftskunden sehen den Preis, beauftragen eine Kurierfahrt, verfolgen die Sendung und prüfen ihre Sammelrechnung (EV#2044). Diese Erweiterung ist seit Dezember 2026 beauftragt (EV#2045).

## Was nicht dazugehört

- Routenplanung und die Verteilung der Sendungen auf Touren.
- Aufträge von Privatkunden. Das Kundenportal ist nur für Geschäftskunden.
- Tankkarten und die Abrechnung von Kraftstoff oder Strom.
- Wartung, Werkstatt und Hauptuntersuchung der Fahrzeuge.
- Der Abzug von Bußgeldern vom Lohn. Die App übergibt nur die Belege an die Lohnbuchhaltung (CX#1603).
- Eine geschätzte Rückkehrzeit der Fahrzeuge. Ob das geht, prüft erst eine Erkundung.
- Eine öffentliche Rangliste mit Namen. Sie ist abgelehnt (CO#1060).

## Wer wofür verantwortlich ist

- **Rautenfink Digital:** Konzept, Entwicklung von App, Kundenportal und Backend, Tests, Betreuung.
- **Kurierdienst Bleifuß, Fuhrparkleitung:** fachliche Freigabe, Pflege der Fahrzeugdaten, Bearbeitung der Bußgelder.
- **Kurierdienst Bleifuß, Vertrieb und Marketing:** Preise, Rahmenverträge und die Einladung der Kunden zum Portal.
- **Kurierdienst Bleifuß, IT:** GitLab mit Bauen, Signieren und Hochladen in die Stores, Betrieb im Rechenzentrum in Nürnberg, die Konten in den App-Stores.
- **Kurierdienst Bleifuß, Geschäftsführung und Betriebsrat:** die Betriebsvereinbarung (EV#1012).
- **Kurierdienst Bleifuß mit der Datenschutzbeauftragten:** die Datenschutz-Folgenabschätzung (CO#1063).

## Wovon der Umfang abhängt

- **Gesetze:** die Straßenverkehrs-Zulassungs-Ordnung mit der Fahrtenbuchauflage, das Ordnungswidrigkeitenrecht mit den Fristen der Anhörung, die DSGVO und das Betriebsverfassungsgesetz.
- **Teile, die andere liefern:** das Firmenkonto (CX#1601), der Push-Dienst der Mobilplattformen (CX#1602) und der Texterkennungsdienst in der EU (CX#1604).
- **Einsatz:** die App nur im eigenen Betrieb, das Kundenportal nur für die eigenen Geschäftskunden. Beide sind kein Produkt für den Markt.
