---
id: 1635
type: requirement
title: "Barrierefrei nach WCAG 2.1 AA"
kind: quality
statement: "Die Fuhrpark-App muss die Erfolgskriterien der WCAG 2.1 auf Stufe AA erfüllen."
description: "Rechtlich gilt das Barrierefreiheitsstärkungsgesetz (BFSG) nicht: Es erfasst Produkte und Dienstleistungen für Verbraucher, und die Fuhrpark-App ist ein internes Werkzeug für Beschäftigte. Der Kurierdienst will die Barrierefreiheit trotzdem, weil auch Beschäftigte mit Sehschwäche oder Farbsehschwäche die App sicher bedienen sollen. Der Wunsch kam im Workshop mit Fahrern und Disposition auf (EV#1023). Nachweis: Prüfung mit Screenreader und großer Schrift auf beiden Plattformen vor jeder Abnahme."
level: system
classification: stakeholder
effectivity: "<=v1"
status: approved
implementation:
  status: partly_implemented
  missing: "Unter Android liest der Screenreader die Kacheln der Fuhrpark-Übersicht ohne den Status des Fahrzeugs vor."
  evidence:
  - https://github.com/example-bleifuss/fuhrpark-app/pull/52
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/44
---
