---
id: 2233
type: flow
title: Foto eines Strafzettels verarbeiten
kind: basic
status: draft
links:
  belongs_to: [1591]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/101
---
Auslöser: Petra hat das Foto eines Strafzettels aufgenommen.

1. **Foto bereinigen.** Die Fuhrpark-App (mobil) entfernt die EXIF-Daten des Fotos (FL#1350 Schritt 2, RQ#1662).
2. **Foto hochladen.** Die Fuhrpark-App (mobil) lädt das Foto zum Belegdienst.
3. **Foto speichern.** Der Belegdienst speichert das Foto verschlüsselt (RQ#1638).
4. **Kopie senden.** Der Belegdienst schickt eine Kopie des Fotos an den Texterkennungsdienst (FL#1350 Schritt 3, ARC9#1681).
5. **Angaben liefern.** Der Texterkennungsdienst liefert die erkannten Angaben zurück.
6. **Angaben zeigen.** Die Fuhrpark-App (mobil) zeigt die erkannten Angaben zur Prüfung (FL#1350 Schritt 4).
7. **Fall anlegen.** Der Belegdienst legt den Fall nach der Prüfung durch die Fuhrparkleitung an und berechnet die Frist (FL#1350 Schritt 6).
