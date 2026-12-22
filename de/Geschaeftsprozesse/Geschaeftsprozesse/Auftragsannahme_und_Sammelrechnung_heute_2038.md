---
id: 2038
type: use_case
title: Auftragsannahme und Sammelrechnung heute
kind: as_is
trigger: Ein Geschäftskunde braucht eine Kurierfahrt.
success: Die Sendung ist zugestellt und steht auf der Sammelrechnung des Monats.
status: draft
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/162
---
So kommt ein Auftrag vor dem Kundenportal zum Kurierdienst und auf die Rechnung.

1. Der Geschäftskunde ruft die Disposition an oder schreibt eine E-Mail.
2. Der Disponent nennt den Preis aus der Preisliste.
3. Der Disponent schreibt den Auftrag auf einen Auftragszettel.
4. Der Disponent teilt den Auftrag einer Tour zu.
5. Die Fahrerin holt die Sendung ab.
6. Die Fahrerin stellt die Sendung zu und lässt den Lieferschein unterschreiben.
7. Die Buchhaltung überträgt am Monatsende alle Auftragszettel in die Sammelrechnung.
8. Der Geschäftskunde prüft die Sammelrechnung.

**Schwachstellen**

- **Schritt 1:** Etwa jeder dritte Auftrag kommt per E-Mail. In der Frühschicht bleibt er liegen, solange das Telefon klingelt.
- **Schritt 2:** Der Preis am Telefon enthält oft keine Zuschläge, etwa für Wartezeit.
- **Schritt 3:** Auf vielen Zetteln fehlt die Kostenstelle des Kunden.
- **Schritt 7:** Die Übertragung dauert zwei Arbeitstage. Unleserliche Zettel gehen zurück an die Disposition.
- **Schritt 8:** Jede fünfte Sammelrechnung löst eine Rückfrage aus (CO#2039).

Die Anrufe der Kunden kommen zu den Anrufen wegen der Fahrzeuge dazu. Nur diese hat die Fuhrpark-App verringert.
