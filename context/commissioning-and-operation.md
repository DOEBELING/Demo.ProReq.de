---
type: context_page
title: Einführung, Betrieb und Abnahme
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/55
---
# Einführung, Betrieb und Abnahme

Die Seite sagt, wie die Fuhrpark-App in den Einsatz kommt, wer sie danach betreibt und wie der Kurierdienst eine Version abnimmt. Die Zahlen zum Betrieb sind Qualitätsanforderungen in Kapitel 7, z. B. die Verfügbarkeit (RQ#1632); hier stehen sie nicht noch einmal.

## Von der Lieferung bis zum Einsatz

| Schritt | Vereinbart |
|---|---|
| Lieferung | Die Pipeline des Kurierdienstes lädt die App in die Verteilung der App-Stores für Firmen und rollt das Backend aus (RQ#1615). |
| Installation | Die Geräteverwaltung der IT installiert die App auf allen Firmen-Smartphones. |
| Übernahme der Daten | Die 38 Fahrzeuge kommen einmal aus der Datei „Fuhrpark_FINAL_v7.xlsx“ in die App. Die Fuhrparkleitung prüft die Liste vor dem Go-live. Alte Buchungen werden nicht übernommen. |
| Ablösung | Ab dem Go-live wird nur noch in der App gebucht; das Schlüsselbrett bleibt. Die Excel-Datei wird nur noch gelesen und nach vier Wochen archiviert. |
| Probebetrieb | Zehn Fahrerinnen und Fahrer nutzen die App vier Wochen vor dem Go-live (EV#1013). Er soll zeigen, dass Buchen am Morgen ohne Anruf klappt. |
| Schulung | Zwei Termine von 20 Minuten in der Frühbesprechung im Depot für alle Fahrerinnen und Fahrer, auf Deutsch; ein Termin von einer Stunde für Disposition, Fuhrparkleitung und Buchhaltung. |
| Dokumentation | Eine Kurzanleitung als PDF und in der App; ein Betriebshandbuch für die IT. |
| Wartung | Rautenfink Digital pflegt die App bis Ende 2029 (EV#1018). |

## Betrieb nach dem Go-live

Den Betrieb übernimmt die IT des Kurierdienstes mit Felix Rademacher (PE#1111) seit dem Go-live am 5. Oktober 2026. Die Agentur ist die zweite Stufe für Fehler in App und Backend.

- **Servicedesk:** die Hotline der IT des Kurierdienstes, Montag bis Samstag von 5 bis 22 Uhr, per Telefon unter +49 911 555 0150 und per Mail.
- **Abhängigkeiten:** Den Vertrag mit dem Texterkennungsdienst hält der Kurierdienst, ebenso die Konten der App-Stores. Plattform und Rechenzentrum gehören der IT.
- **Änderungen:** Jede neue Version kommt nur über die Pipeline. Im Weihnachtsgeschäft gilt ein Änderungsstopp (EV#1016).

Störungen bekommen eine Stufe. Einzelne Störungen sind Tickets im System der IT, nie Elemente dieses Buchs.

| Stufe | Beispiel | Annahme |
|---|---|---|
| kritisch | Niemand kann buchen. | in 30 Minuten (RQ#1643) |
| hoch | Strafzettel lassen sich nicht hochladen. | am selben Tag |
| normal | Ein Text ist falsch, eine Liste sortiert falsch. | mit der nächsten Version |

Eine kritische Störung bekommt nach der Behebung eine Ursachenanalyse durch die Agentur, innerhalb von fünf Arbeitstagen.

## Abnahme

Der Kurierdienst nimmt jede Version nach sechs Wochen Betrieb ab. Abnahme ist ein Akt des Kunden; ein grüner Test ist nur ein Nachweis dafür.

**Kriterien:**

1. Alle Testfälle der Version sind auf der Abnahmeumgebung bestanden; der Testbericht dieses Buchs zeigt das.
2. Es gibt keinen offenen Fehler der Stufe „kritisch“ oder „hoch“.
3. Die Qualitätsanforderungen der Version sind gemessen, z. B. die Buchung im Morgenpeak (RQ#1630).
4. Die Datenschutz-Folgenabschätzung deckt die Version ab.

**Ablauf:** Petra Wendel (PE#1106) prüft die Kriterien mit Felix Rademacher und Clara Neumeier (PE#1101). Sind nur noch Fehler der Stufe „normal“ offen, kann der Kurierdienst unter Vorbehalt abnehmen. Der Vorbehalt nennt die Testfälle, die noch fehlen, und den Termin für den Nachtest. Ein Fehler der Stufe „kritisch“ oder „hoch“ verschiebt die Abnahme, bis er behoben ist. Die Termine der Abnahme stehen in Kapitel 8.

**Stand von v1:** Seit dem 18. November 2026 ist v1 unter Vorbehalt abgenommen (EV#1015). Der Testbericht vom 30. November zeigt 25 bestandene Testfälle und zwei, die noch fehlen: Der Hinweis auf ein unlesbares Foto kommt zu spät (TC#1513), und der Bildschirmleser liest beim Buchen nicht alles vor (TC#1533). Beides sind Fehler der Stufe „normal“. Der Nachtest ist am 19. Januar 2027 (EV#2025). Die fünf Testfälle ohne Ergebnis gehören zu v2.

- Fahrzeugdaten einmalig übernehmen (RQ#1935)
- Probebetrieb vor dem Go-live (RQ#1936)
- Schulung aller Nutzergruppen (RQ#1937)
- Kurzanleitung und Betriebshandbuch (RQ#1938)
- Kriterien der Abnahme (RQ#1939)
- Wartung bis Ende 2029 (RQ#1940)
