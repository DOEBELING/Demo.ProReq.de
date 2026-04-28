---
type: context_page
title: Vom Heckaufkleber bis zur App
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/52
---
Diese Seite zeigt, wie die Grundelemente auf den Medien des Kurierdienstes aussehen: in der Fuhrpark-App, auf den Fahrzeugen und auf Papier. Farben, Schrift und Logo selbst beschreibt die Seite „Logo, Farben und Schrift“; hier steht nur, was zum Medium gehört.

## Oberfläche der Fuhrpark-App

- **App-Icon:** das Bildzeichen in Weiß auf Bleifuß-Orange (CS#1792).
- **Startbildschirm:** das breite Logo auf Asphalt, darunter der Tempostreifen. Er ist der einzige Ort der App mit dem Claim.
- **Kopf jeder Ansicht:** Titel in Asphalt auf Flügelweiß, ohne Logo.
- **Untere Leiste:** vier Reiter mit Linien-Icons (CS#1795); der aktive Reiter ist Bleifuß-Orange.
- **Hauptschaltfläche:** Bleifuß-Orange mit Beschriftung in Asphalt (CS#1790).
- **Fahrzeugkarte:** Nebelgrau, mit interner Nummer groß und Kennzeichen klein. Der Zustand „frei“ steht in Parkgrün mit Haken-Icon.
- **Strafzettel:** keine Akzentfarbe, kein Wortspiel. Eine Frist, die in drei Tagen abläuft, steht in Signalrot mit Uhr-Icon.
- **Schutzengel des Monats:** Schutzengel-Blau mit dem Flügel-Icon.

Kontrast und Schriftgröße sind Anforderungen des Lasten- und Pflichtenhefts, Kapitel 7. Wie die Farben im Code als Variablen stehen, beschreibt die Architektur; die Datei liegt im Repository der App (siehe „Ablage der Markendateien“).

## Fahrzeuge

![Transporter Sprinter 7 in der Seitenansicht: Logo, Claim und der schräge Tempostreifen in Orange](bleifuss-transporter.svg)

Alle 38 Fahrzeuge tragen dieselbe Beschriftung:

- **Seiten:** der Tempostreifen in Bleifuß-Orange über die ganze Länge, darüber das breite Logo.
- **Heck:** das gestapelte Logo mit dem Claim „Schnell. Aber nicht zu schnell.“ und die interne Nummer des Fahrzeugs (CS#1801). Bei den Transportern ist der Aufkleber 60 cm breit, bei den kleinen Elektroautos 40 cm. Die Nummer steht rechts unten, 8 cm hoch, in Asphalt.
- **Schlüsselanhänger:** orange, mit derselben internen Nummer. So passen Haken am Schlüsselbrett, Anhänger, Heck und App zusammen.

Der Claim am Heck hat sich in der Stadt herumgesprochen. Hupen auf der Autobahn ist seitdem seltener geworden, sagt die Disposition.

## Geschäftsausstattung

- **Brief:** breites Logo oben rechts, Fußzeile mit der Rechtsform und der Adresse in Kiesgrau. Die Vorlage für die Fahrerbenennung ist ein solcher Brief.
- **Mailsignatur:** Name, Funktion, Telefon nach der Markenregel zu Schreibweisen (CS#1802), ohne Logo-Grafik.
- **Visitenkarte:** Vorderseite Asphalt mit negativem Logo, Rückseite Flügelweiß.

## Aushänge im Depot

Ein Aushang am Schlüsselbrett erklärt beim Go-live, wie man ein Fahrzeug in der App bucht. Er nutzt das gestapelte Logo, kurze Sätze mit „du“ und einen QR-Code zur App. Die Aktion selbst gehört zur Kommunikationsstrategie.
