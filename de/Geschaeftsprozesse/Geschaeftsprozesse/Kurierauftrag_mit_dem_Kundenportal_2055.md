---
id: 2055
type: use_case
title: Kurierauftrag mit dem Kundenportal
kind: to_be
primary_actor: 2047
trigger: Ein Geschäftskunde braucht eine Kurierfahrt.
goal: Eine Kurierfahrt ist ohne Anruf beauftragt, und ihr Stand ist jederzeit zu sehen.
success: Die Sendung ist zugestellt, und der Geschäftskunde kennt jederzeit ihren Stand.
status: draft
links:
  ordered_children: [2057, 2058, 2059]
  supporting_actor: [1301, 1302]
  supports_goal: [2042]
  replaces: [2038]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
So läuft ein Kurierauftrag mit dem Kundenportal. Der Ablauf ersetzt die Auftragsannahme von heute (UC#2038).

Schritt 3 bleibt Handarbeit der Disposition. Die Planung der Touren gehört nicht zum Projekt. Wer lieber anruft, wird weiter bedient; dann legt die Disposition den Kurierauftrag im Kundenportal an.
