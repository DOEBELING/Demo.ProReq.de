---
id: 1062
type: change_request
title: Reservierung über Nacht für Frühtouren
kind: content_change
status: accepted
priority: 3
links:
  affects: [1321, 1415, 1505, 2210]
  adds: [2238, 2239, 2240]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/131
---
Dennis Brandt (PE#1109) fährt oft die Tour um 5:30 Uhr. Er möchte am Vorabend ein Fahrzeug für den nächsten Morgen reservieren (UC#1321). In Version v1 ist eine Reservierung nur am selben Tag möglich. Der Aufwand liegt nach erster Schätzung bei zwei Personentagen; die Änderung kommt mit Version v2 (EV#1017), nach dem Änderungsstopp (EV#1016).

**Vertrag:** Das Konzept vom 12. Mai 2026 ist Teil des Vertrags (RQ#1944). Es sagt nur die Reservierung für denselben Tag zu (RQ#1415) und nennt diesen Antrag als offen. Die Änderung gehörte also nicht zum vereinbarten Umfang.

**Folgen der Zusage:** Zur Reservierung für denselben Tag (RQ#1415) kommt eine zweite Anforderung (RQ#2238), mit eigenem Ablauf (FL#2239) und eigenem Testfall (TC#2240). Der alte Testfall (TC#1505) gilt nur bis Version v1, denn er prüft, dass die App den nächsten Tag nicht anbietet.

**Entscheidung:** angenommen und beauftragt, am 23. Dezember 2026 von Heiko Bleifuß (EV#2237). Am Tag davor hatte er am Telefon nach der Funktion gefragt (EV#2149), aber ein Anruf ist kein Auftrag.