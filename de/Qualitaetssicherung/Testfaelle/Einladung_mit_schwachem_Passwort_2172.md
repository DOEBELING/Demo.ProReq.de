---
id: 2172
type: test_case
title: Einladung mit schwachem Passwort
preconditions: „kunde-01“ hat das Recht „Zugänge verwalten“. „Passwort1234“ steht auf der Testliste gestohlener Passwörter.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: E-Mail-Adressen „neu-01@wackelzahn.example“ und „neu-02@wackelzahn.example“; Passwörter mit 11, 12 und 16 Zeichen.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2153]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. **Zwei Personen einladen.** „kunde-01“ lädt beide Adressen nur mit dem Recht „Bestellen“ ein.
   - Erwartet: Beide Adressen haben eine Einladung.
2. **Kurzes Passwort wählen.** „neu-01“ öffnet den Link und wählt ein Passwort mit 11 Zeichen (RQ#2164).
   - Erwartet: Das Kundenportal lehnt das Passwort ab, weil es zu kurz ist.
3. **Gestohlenes Passwort wählen.** „neu-01“ wählt „Passwort1234“ (RQ#2165).
   - Erwartet: Das Kundenportal lehnt das Passwort ab, weil es gestohlen ist.
4. **Sicheres Passwort wählen.** „neu-01“ wählt ein Passwort mit 16 Zeichen und meldet sich als „NEU-01@wackelzahn.example“ an (RQ#2161, RQ#2162).
   - Erwartet: „neu-01@wackelzahn.example“ ist angemeldet und sieht „Bestellen“, aber nicht „Rechnungen freigeben“.
5. **Abgelaufenen Link öffnen.** „neu-02“ öffnet den Link nach 72 Stunden und einer Minute (RQ#2163).
   - Erwartet: Das Kundenportal lehnt den Link ab.
