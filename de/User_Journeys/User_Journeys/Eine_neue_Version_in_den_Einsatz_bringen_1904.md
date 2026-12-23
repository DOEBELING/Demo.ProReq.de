---
id: 1904
type: user_journey
title: Eine neue Version in den Einsatz bringen
primary_actor: 1899
trigger: Mira hat am Ende eines Sprints eine Version fertig, die der Kurierdienst abnehmen soll.
goal: Mira liefert die Version über die Pipeline aus, und ein Fehler der Stufe „kritisch“ wird in 30 Minuten angenommen.
success: Die Version läuft im Einsatz, und der Servicedesk der IT kann jede Störung dem Team in einem Schritt übergeben.
effectivity: "<=v1"
status: specified
links:
  ordered_children: [1905, 1906]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/145
---
Eine fertige Version muss zu den Nutzer:innen kommen und dort laufen. Diese User Journey umfasst das Ausliefern der Version und das Beheben kritischer Störungen.

### Beispiel

Am Ende eines Sprints ist eine geprüfte Version fertig. Mira signiert sie und liefert sie über die Pipeline des Kurierdienstes aus. Zwei Tage später meldet der Servicedesk der IT eine Störung der Stufe „kritisch“. Mira nimmt sie nach 20 Minuten an, findet die Ursache und liefert die Behebung aus. Innerhalb von fünf Arbeitstagen schreibt sie auf, wie es dazu kam.
