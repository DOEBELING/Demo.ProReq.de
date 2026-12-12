---
id: 1518
type: test_case
title: Fall mit Begründung bestreiten
preconditions: Der Fall ist „fahrer-02“ zugeordnet.
environment: Testumgebung mit Mocks für Texterkennung, Firmenkonto und Push-Dienst (RQ#1668), nur erfundene Testdaten (RQ#1667).
test_data: Testkonto „fahrer-02“; Begründungen „nein“ (4 Zeichen) und „Übergabe 14 Uhr“ (15 Zeichen).
expected_result: Die App lehnt „nein“ ab und nimmt „Übergabe 14 Uhr“ an. Die Fuhrparkleitung sieht die Begründung neben der Buchung.
effectivity: "<=v1"
status: approved
links:
  belongs_to: [1357]
  verifies: [1451]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/77
---
1. Der Fahrer wählt „Ich bin nicht gefahren“ und gibt „nein“ ein.
2. Der Fahrer gibt „Übergabe 14 Uhr“ ein.
3. Die Fuhrparkleitung öffnet den Fall.
