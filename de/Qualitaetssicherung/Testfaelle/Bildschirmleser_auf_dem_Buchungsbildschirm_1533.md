---
id: 1533
type: test_case
title: Bildschirmleser auf dem Buchungsbildschirm
preconditions: VoiceOver (iOS) und TalkBack (Android) sind eingeschaltet.
environment: Testgeräte mit iOS 17 und Android 12, Testumgebung.
test_data: Testkonto „fahrerin-05“, freies Fahrzeug „N-TE 112“.
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1635]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. **Liste vorlesen lassen.** fahrerin-05 öffnet die Liste der freien Fahrzeuge mit Bildschirmleser (RQ#1635).
   - Erwartet: Der Bildschirmleser liest Kennzeichen, Haken und Ende der Fahrt vor. Jede Schaltfläche hat einen Namen.
2. **Mit Gesten buchen.** fahrerin-05 bucht „N-TE 112“ nur mit Gesten des Bildschirmlesers (RQ#1635).
   - Erwartet: Die Buchung gelingt ohne Blick auf den Bildschirm.
