---
id: 2172
type: test_case
title: Einladung mit schwachem Passwort
preconditions: „kunde-01“ hat das Recht „Zugänge verwalten“. „Passwort1234“ steht auf der Testliste gestohlener Passwörter.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: E-Mail-Adressen „neu-01@wackelzahn.example“ und „neu-02@wackelzahn.example“; Passwörter mit 11, 12 und 16 Zeichen.
expected_result: Nach Schritt 1 haben beide Adressen eine Einladung. In Schritt 2 lehnt das Kundenportal das Passwort ab, weil es zu kurz ist. In Schritt 3 lehnt es das Passwort ab, weil es gestohlen ist. Nach Schritt 4 ist „neu-01@wackelzahn.example“ angemeldet und sieht „Bestellen“, aber nicht „Rechnungen freigeben“. In Schritt 5 lehnt das Kundenportal den Link ab.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2153]
  verifies: [2161, 2162, 2163, 2164, 2165]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. „kunde-01“ lädt beide Adressen nur mit dem Recht „Bestellen“ ein.
2. „neu-01“ öffnet den Link und wählt ein Passwort mit 11 Zeichen.
3. „neu-01“ wählt „Passwort1234“.
4. „neu-01“ wählt ein Passwort mit 16 Zeichen und meldet sich als „NEU-01@wackelzahn.example“ an.
5. „neu-02“ öffnet den Link nach 72 Stunden und einer Minute.
