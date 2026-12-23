---
id: 2174
type: test_case
title: Passwort vergessen mit unbekannter Adresse
preconditions: „kunde-01@wackelzahn.example“ hat einen Zugang, „fremd-01@wackelzahn.example“ nicht.
environment: Testumgebung mit erfundenen Testdaten (RQ#1667).
test_data: E-Mail-Adressen „kunde-01@wackelzahn.example“ und „fremd-01@wackelzahn.example“.
effectivity: ">=v2"
status: draft
links:
  belongs_to: [2155]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/167
---
1. **Bekannte Adresse eingeben.** Der Tester fordert für „kunde-01@wackelzahn.example“ ein neues Passwort an.
2. **Unbekannte Adresse eingeben.** Der Tester fordert für „fremd-01@wackelzahn.example“ ein neues Passwort an (RQ#2168).
   - Erwartet: Das Kundenportal zeigt denselben Text wie in Schritt 1.
3. **Postfächer öffnen.** Der Tester öffnet beide Postfächer.
   - Erwartet: Nur bei „kunde-01@wackelzahn.example“ liegt eine E-Mail mit einem Link.
