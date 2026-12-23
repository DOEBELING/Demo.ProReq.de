---
id: 1380
type: flow
title: Mit dem Firmenkonto anmelden
kind: basic
priority: 1
effectivity: "<=v1"
status: approved
implementation:
  status: verified
  missing: null
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/14
  - https://github.com/example-bleifuss/fuhrpark-app/blob/3f9c2a1/app/src/auth/SignIn.kt#L26
links:
  belongs_to: [1329]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/22
---
Auslöser: Lena öffnet die Fuhrpark-App zum ersten Mal auf ihrem Firmen-Smartphone.

1. **Anmeldung starten.** Lena wählt „Mit Firmenkonto anmelden“.
2. **Konto bestätigen.** Lena meldet sich mit ihrem Firmenkonto und dem zweiten Faktor an (RQ#1617, RQ#1636).
3. **Rolle übernehmen.** Die Fuhrpark-App übernimmt Lenas Rolle „Fahrerin“ aus dem Firmenkonto (RQ#1476, RQ#1931, RQ#1670).
4. **Angemeldet bleiben.** Die Fuhrpark-App hält Lena bis zum Ende ihrer Schicht angemeldet, höchstens 14 Stunden (RQ#1637).

Weiter mit dem Use Case, der die Anmeldung einschließt.
