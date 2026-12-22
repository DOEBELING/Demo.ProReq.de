---
id: 1202
type: use_case
title: Fahrzeugvergabe mit der App
kind: to_be
trigger: Eine Fahrerin oder ein Fahrer braucht für die nächste Tour ein Fahrzeug.
success: Die Fahrerin fährt mit einem gebuchten Fahrzeug los, und die Buchung zeigt jederzeit, wer es hat.
status: approved
links:
  ordered_children: [1320, 1322, 1321, 1323]
  replaces: [1201]
  supports_goal: [1224]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/24
---
So läuft die Vergabe mit der Fuhrpark-App. Sie ersetzt die Fahrzeugvergabe von heute (UC#1201).

1. Die Fahrerin sucht in der Fuhrpark-App ein freies Fahrzeug.
2. Die Fahrerin bucht das Fahrzeug für die Dauer ihrer Tour.
3. Die Fahrerin holt den Schlüssel vom Haken des Fahrzeugs am Schlüsselbrett.
4. Die Fahrerin übernimmt das Fahrzeug in der Fuhrpark-App.
5. Die Fahrerin fährt die Tour.
6. Die Fahrerin gibt das Fahrzeug in der Fuhrpark-App zurück.
7. Die Fahrerin hängt den Schlüssel an den Haken des Fahrzeugs.

Für geplante Touren reserviert die Disposition das Fahrzeug schon am Vortag. Die Fahrerin beginnt dann bei Schritt 3. Die Disposition sieht in der Fuhrpark-Übersicht jederzeit, wer welches Fahrzeug gebucht oder reserviert hat. Sie muss dafür niemanden anrufen.

**Regeln der Schritte**

- **Schritt 2:** Nur wer einen kontrollierten Führerschein hat, bucht ein Fahrzeug (RQ#1231). Eine Buchung dauert höchstens 12 Stunden (RQ#1230). Bei zwei Wünschen für dasselbe Fahrzeug geht eine Kundentour vor (RQ#1238).
- **Schritt 4:** Eine Reservierung verfällt 30 Minuten nach ihrem Beginn, wenn niemand das Fahrzeug übernimmt (RQ#1235).
- **Schritt 6:** Wer zurückgibt, lässt genug Kraftstoff oder Akkuladung für die nächste Tour im Fahrzeug (RQ#1239).

Jeder Schlüssel hat einen festen, nummerierten Haken. Die Suche nach einem Schlüssel fällt damit weg. Das alte Schlüsselbrett mit Zettel bleibt nach dem Start drei Monate als Rückfallebene (siehe Veränderung und Übergang).
