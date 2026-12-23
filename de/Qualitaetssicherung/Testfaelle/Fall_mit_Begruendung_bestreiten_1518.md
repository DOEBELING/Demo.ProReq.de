---
id: 1518
type: test_case
title: Fall mit Begründung bestreiten
preconditions: Der Fall ist „fahrer-02“ zugeordnet.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrer-02“; Begründungen „nein“ (4 Zeichen) und „Übergabe 14 Uhr“ (15 Zeichen).
effectivity: "<=v1"
status: specified
links:
  belongs_to: [1357]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
1. **Zu kurz begründen.** fahrer-02 wählt „Ich bin nicht gefahren“ und gibt „nein“ ein (RQ#1451).
   - Erwartet: Die App lehnt „nein“ ab.
2. **Ausreichend begründen.** fahrer-02 gibt „Übergabe 14 Uhr“ ein.
   - Erwartet: Die App nimmt „Übergabe 14 Uhr“ an.
3. **Fall öffnen.** Die Fuhrparkleitung öffnet den Fall.
   - Erwartet: Die Fuhrparkleitung sieht die Begründung neben der Buchung.
