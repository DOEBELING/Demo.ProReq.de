---
id: 1591
type: realization
title: 'Strafzettel hochladen: Realisierung'
status: approved
links:
  belongs_to: [1324]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/101
---
Die mobile App (ARC5#1650) entfernt die EXIF-Daten des Fotos und lädt es zum Belegdienst (ARC5#1653). Der Belegdienst speichert das Foto verschlüsselt und schickt eine Kopie an den Texterkennungsdienst (CX#1604).

Die erkannten Angaben gehen an die App zurück. Erst nach der Prüfung durch die Fuhrparkleitung legt der Belegdienst den Fall an und berechnet die Frist. Bleibt die Antwort der Texterkennung aus, zeigt die App die Felder für die Eingabe von Hand.
