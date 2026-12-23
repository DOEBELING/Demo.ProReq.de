---
id: 2233
type: flow
title: Angaben automatisch auslesen
kind: basic
status: draft
links:
  belongs_to: [1591]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/101
---
1. **EXIF-Daten entfernen.** Die Fuhrpark-App (mobil) entfernt die EXIF-Daten aus dem Foto (RQ#1662).
2. **Foto hochladen.** Die Fuhrpark-App (mobil) lädt das Foto zum Belegdienst hoch.
3. **Foto speichern.** Der Belegdienst speichert das Foto verschlüsselt (RQ#1638).
4. **Kopie verschicken.** Der Belegdienst schickt eine Kopie des Fotos an den Texterkennungsdienst (FL#1350 Schritt 3, ARC9#1681).
5. **Angaben auslesen.** Der Texterkennungsdienst liest die Angaben aus dem Foto und schickt sie an den Belegdienst.
6. **Angaben weitergeben.** Der Belegdienst gibt die erkannten Angaben an die Fuhrpark-App (mobil) weiter.
7. **Bestätigte Angaben senden.** Die Fuhrpark-App (mobil) schickt die Angaben an den Belegdienst, sobald die Fuhrparkleitung sie geprüft hat (FL#1350 Schritt 4).
8. **Fall anlegen.** Der Belegdienst legt den Fall mit den Angaben und dem Foto an (FL#1350 Schritt 5).
9. **Frist berechnen.** Der Belegdienst berechnet die Frist für die Antwort an die Bußgeldstelle (FL#1350 Schritt 6).
