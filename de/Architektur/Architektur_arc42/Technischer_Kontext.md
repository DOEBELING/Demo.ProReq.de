---
type: context_page
title: Technischer Kontext
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
arc42_chapter: 3
---
# Technischer Kontext

Die Tabelle zeigt, über welchen Kanal die fachlichen Daten die Grenze der Fuhrpark-App überqueren. Was jeweils ausgetauscht wird, steht bei den Nachbarsystemen; den fachlichen Kontext zeichnet das Buch aus Akteuren und Nachbarsystemen.

| Partner | Daten | Kanal und Format |
|---|---|---|
| Fuhrpark-App auf dem Smartphone | Buchungen, Rückgaben, Fotos, Übersicht | HTTPS mit TLS 1.3, JSON; Fotos als JPEG ohne EXIF-Daten |
| Firmenkonto (CX#1601) | Anmeldung mit Rolle | OpenID Connect über HTTPS (ARC9#1684) |
| Push-Dienst der Mobilplattformen (CX#1602) | kurze Hinweise ohne Personendaten | die Push-Schnittstellen von iOS und Android über HTTPS |
| Texterkennungsdienst (CX#1604) | Foto hin, erkannte Felder zurück | HTTPS mit TLS 1.3, JSON; Rechenzentrum in der EU |
| Lohnbuchhaltung (CX#1603) | Monatsliste der bezahlten Bußgelder | CSV-Datei in UTF-8 auf einem Netzlaufwerk der Buchhaltung, einmal im Monat |

## Was bei den Schnittstellen schiefgehen kann

- Neue Formulare der Bußgeldstellen liest die Texterkennung schlechter. Das ist im November 2026 schon passiert (CO#1706).
- Fällt das Firmenkonto aus, meldet sich niemand neu an (CO#1705).
- Die Monatsliste für die Lohnbuchhaltung ist eine Datei ohne Rückmeldung. Die Buchhaltung prüft deshalb jeden Monat die Summe gegen die Bescheide.
