---
id: 1533
type: test_case
title: "Bildschirmleser auf dem Buchungsbildschirm"
preconditions: VoiceOver (iOS) und TalkBack (Android) sind eingeschaltet.
environment: Testgeräte mit iOS 17 und Android 12, Testumgebung.
test_data: Testkonto „fahrerin-05“, freies Fahrzeug „N-TE 112“.
expected_result: Der Bildschirmleser liest Kennzeichen, Haken und Ende der Fahrt vor. Jede Schaltfläche hat einen Namen. Die Buchung gelingt ohne Blick auf den Bildschirm.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1635]
  verifies: [1635]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
---
1. Die Testperson öffnet die Liste der freien Fahrzeuge mit Bildschirmleser.
2. Die Testperson bucht „N-TE 112“ nur mit Gesten des Bildschirmlesers.
