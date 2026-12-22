---
type: context_page
title: Datenschutzkonzept mit DSFA
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/41
arc42_chapter: 8
---
# Datenschutzkonzept mit DSFA

Die Fuhrpark-App verarbeitet Daten über Beschäftigte: wer wann welches Fahrzeug fuhr und wer welchen Verstoß beging. Die Seite erklärt, wie die Bausteine diese Daten schützen, und fasst die Datenschutz-Folgenabschätzung (DSFA) nach Art. 35 DSGVO zusammen. Verantwortlicher ist der Kurierdienst; die Agentur Rautenfink Digital verarbeitet im Auftrag.

## Welche Daten wofür

| Daten | Zweck | Rechtsgrundlage nach Prüfung der Datenschutzbeauftragten |
|---|---|---|
| Buchungen und Rückgaben | Fahrzeugvergabe | Art. 6 Abs. 1 lit. b DSGVO, Arbeitsvertrag |
| Strafzettel mit Foto | Fahrerermittlung und Fahrerbenennung | Art. 6 Abs. 1 lit. f DSGVO, berechtigtes Interesse: keine Fahrtenbuchauflage |
| Tempoverstöße je Monat (v2) | Monatsauswertung | Betriebsvereinbarung als Kollektivvereinbarung nach Art. 88 DSGVO (RQ#1612) |
| Teilnahme am „Schutzengel des Monats“ (v2) | öffentliche Würdigung | Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO, als Opt-in |

Andere Zwecke sind ausgeschlossen (RQ#1611). Die App kann deshalb nicht beantworten, wo jemand am Dienstag war.

## Wie die Architektur schützt

- **Pseudonyme in der Auswertung.** Der Auswertungsdienst kennt keine Namen (ARC9#1683); nur der Buchungsdienst löst sie auf (RQ#1669).
- **Anmeldung mit zweitem Faktor.** Jede Person meldet sich mit ihrem Firmenkonto an (ARC9#1684).
- **Verschlüsselte Fotos.** Fotos liegen verschlüsselt auf dem Gerät und im Backend (RQ#1638); vor dem Hochladen fallen die EXIF-Daten weg (RQ#1662).
- **Protokoll jedes Zugriffs.** Jeder Blick auf einen Strafzettel ist protokolliert (RQ#1639).
- **Keine Namen in Hinweisen und Protokollen.** Push-Hinweise und technische Protokolle tragen nur Nummern (RQ#1663).
- **Speicherort.** Alle Daten liegen in Nürnberg (RQ#1610); nur die Texterkennung arbeitet für Sekunden in einem EU-Rechenzentrum (ARC9#1681).
- **Löschen.** Fotos verschwinden drei Jahre nach dem Ende des Verfahrens (RQ#1616). Ob das zur Aufbewahrung von Buchungsbelegen passt, ist offen (CO#1704).

## Zusammenfassung der DSFA

Eine DSFA war nötig, weil die Monatsauswertung das Verhalten von Beschäftigten systematisch auswertet. Der Kurierdienst hat sie verantwortet; Dr. Miriam Sauer (PE#1112) hat beraten, und die Agentur hat das System beschrieben (CO#1063). Erarbeitet wurde sie im Datenschutz-Workshop am 26. März 2026 (EV#1027). Nach der Einigung mit dem Betriebsrat (EV#1028) lag sie im Juni 2026 vor.

| Risiko für die Beschäftigten | Maßnahme | Restrisiko |
|---|---|---|
| Bloßstellung durch eine öffentliche Rangliste | keine öffentliche Rangliste; namentlich sieht nur die Fuhrparkleitung (RQ#1612) | gering |
| Überwachung über den Zweck hinaus, z. B. von Aufenthaltsorten | Zweckbindung ohne freie Abfrage (RQ#1611) | gering |
| Unbefugter Zugriff auf Bescheide | zweiter Faktor, Rollen, Protokoll, Verschlüsselung | gering |
| Weitergabe an den Texterkennungsdienst | Vertrag zur Auftragsverarbeitung, keine Speicherung, Rechenzentrum in der EU (CO#1701) | gering |
| Erraten von Pseudonymen in kleinen Gruppen | Teamwert erst ab fünf Personen, noch zu bestätigen (CO#1703) | mittel |
| Verlorenes Smartphone | erneute Entsperrung, Sperre aus der Ferne, Ende der Sitzung (CO#1702) | mittel |

**Ergebnis:** Das Risiko ist mit den Maßnahmen vertretbar. Eine Konsultation der Aufsichtsbehörde nach Art. 36 DSGVO ist nicht nötig. Die DSFA wird vor dem Go-live von v2 erneut geprüft, weil erst v2 die Monatsauswertung bringt.
