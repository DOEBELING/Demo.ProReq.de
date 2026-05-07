---
id: 1250
type: glossary_term
title: Fahrzeug
kind: business_object
definition: Ein Transporter oder Elektro-Kleinwagen des Kurierdienstes, den Fahrer für Touren und Privatfahrten nutzen.
states: [verfügbar, in der Werkstatt, ausgemustert]
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/12
---
Der Kurierdienst hat 38 Fahrzeuge: 30 Transporter und 8 Elektro-Kleinwagen. Jedes Fahrzeug hat ein Kennzeichen, einen festen Stellplatz auf dem Hof und einen nummerierten Haken für seinen Schlüssel.

Ein Fahrzeug hat zu einem Zeitpunkt höchstens eine Buchung (CX#1251) oder eine Reservierung (CX#1252). Zu einem Fahrzeug gehören beliebig viele Verstöße (CX#1253).

Ein neues Fahrzeug ist **verfügbar**, sobald die Fuhrparkleitung es aufnimmt. Nach einem Schaden oder zur Inspektion ist es **in der Werkstatt** und kann nicht gebucht werden. Am Ende des Leasingvertrags ist es **ausgemustert**; seine Buchungen bleiben für spätere Verstöße erhalten.
