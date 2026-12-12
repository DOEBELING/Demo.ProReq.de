---
id: 1310
type: use_case
title: Vom Schlüsselbrett zur Tour
kind: user_journey
primary_actor: 1301
trigger: Lena kommt um 6:40 Uhr ins Depot und braucht für ihre Tour einen Transporter.
goal: Lena fährt pünktlich los und gibt das Fahrzeug abends ohne Rückfragen zurück.
success: Das Fahrzeug ist gebucht, abgeholt und zurückgegeben. Jede Fahrt hat einen Namen.
priority: 1
effectivity: "<=v1"
status: approved
links:
  ordered_children: [1322, 1321, 1320, 1323]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/10
---
**Fahrzeug finden.** Lena will wissen, welches Fahrzeug heute frei ist. Die Disposition sieht dazu den ganzen Fuhrpark auf einen Blick.

**Buchen.** Für geplante Touren sichert die Disposition ein Fahrzeug schon vorher. So wartet der Transporter auf Lena, wenn sie kommt.

**Abholen.** Im Depot bucht Lena ein freies Fahrzeug oder übernimmt ihre Reservierung. Sie nimmt den Schlüssel vom Haken und fährt los.

**Zurückgeben.** Nach der Tour gibt Lena das Fahrzeug in der App zurück und hängt den Schlüssel an seinen Haken. Das Fahrzeug ist sofort wieder frei.
