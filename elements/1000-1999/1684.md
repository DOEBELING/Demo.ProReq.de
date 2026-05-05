---
id: 1684
type: architecture_decision
title: Anmeldung über OpenID Connect mit dem Firmenkonto
status: approved
links:
  addresses: [1617, 1636, 1637]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/36
---
## Context

Die Fuhrpark-App braucht eine Anmeldung mit Rollen. Der Verzeichnisdienst des Kurierdienstes (CX#1601) bietet OpenID Connect und SAML an.

## Decision Drivers

- Jede Person meldet sich mit dem Firmenkonto an (RQ#1617).
- Jede Anmeldung verlangt einen zweiten Faktor (RQ#1636).
- Eine Sitzung endet nach 14 Stunden (RQ#1637).

## Options

- **A:** OpenID Connect mit dem Ablauf für mobile Apps (Authorization Code mit PKCE).
- **B:** SAML über eine Web-Ansicht in der App.
- **C:** eigene Konten mit Passwort in der Fuhrpark-App.

## Decision

A. OpenID Connect ist für mobile Apps gemacht. Der zweite Faktor und die Dauer der Sitzung kommen aus dem Firmenkonto; die App setzt sie nicht selbst um.

B verliert, weil SAML für Browser gemacht ist und in einer App umständlich bleibt. C verstößt gegen die Vorgabe zum Firmenkonto (RQ#1617).

## Consequences

- Gut: Verlässt eine Person den Kurierdienst, sperrt die IT ein Konto, und die App ist mit gesperrt.
- Gut: Die App speichert keine Passwörter.
- Schlecht: Fällt der Verzeichnisdienst aus, kann sich niemand neu anmelden (CO#1705).
