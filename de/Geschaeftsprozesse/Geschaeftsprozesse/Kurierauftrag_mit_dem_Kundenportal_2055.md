---
id: 2055
type: use_case
title: Kurierauftrag mit dem Kundenportal
kind: to_be
trigger: Ein Geschäftskunde braucht eine Kurierfahrt.
success: Die Sendung ist zugestellt, und der Geschäftskunde kennt jederzeit ihren Stand.
status: draft
links:
  ordered_children: [2057, 2058, 2059]
  supports_goal: [2042]
  replaces: [2038]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/163
---
So läuft ein Kurierauftrag mit dem Kundenportal. Der Ablauf ersetzt die Auftragsannahme von heute (UC#2038).

Schritt 3 bleibt Handarbeit der Disposition. Die Planung der Touren gehört nicht zum Projekt. Wer lieber anruft, wird weiter bedient; dann legt die Disposition den Kurierauftrag im Kundenportal an.

**Regeln der Schritte**

- **Schritt 1:** Der Festpreis folgt aus Zone und Größe (RQ#2051).
- **Schritt 2:** Ein bestätigter Festpreis steigt nicht (RQ#2052). Jeder Kurierauftrag nennt eine Kostenstelle (RQ#2054). Stornieren ist bis zur Abholung kostenlos (RQ#2053).
