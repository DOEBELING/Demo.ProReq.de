---
type: topics
required: []
topics:
  abhaengigkeiten: {name: "Abhängigkeiten"}
  anmeldung: {name: "Anmeldung"}
  auswertung: {name: "Auswertung"}
  barrierefreiheit: {name: "Barrierefreiheit"}
  datenschutz: {name: "Datenschutz"}
  feature-flags: {name: "Feature-Flags"}
  fehlerbehandlung: {name: "Fehlerbehandlung"}
  offline: {name: "Offline"}
  pipeline: {name: "Pipeline"}
  schnittstellen: {name: "Schnittstellen"}
  test: {name: "Test"}
  zeit: {name: "Zeit"}
  projektabwicklung: {name: {de: "Projektabwicklung", en: "Project execution"}}
  inbetriebnahme: {name: {de: "Inbetriebnahme und Betrieb", en: "Commissioning and operation"}}
  loesungstechnik: {name: {de: "Technik der Lösung", en: "Technology of the solution"}}
  fuhrpark-app: {name: {de: "Fuhrpark-App", en: "Fleet App"}}
  app-konto: {name: {de: "Benutzerkonto", en: "User account"}, parent: fuhrpark-app}
  app-vergabe: {name: {de: "Fahrzeuge vergeben", en: "Allocate vehicles"}, parent: fuhrpark-app}
  app-buchen: {name: {de: "Buchen", en: "Book"}, parent: app-vergabe}
  app-reservieren: {name: {de: "Reservieren", en: "Reserve"}, parent: app-vergabe}
  app-schluessel: {name: {de: "Schlüssel", en: "Key"}, parent: app-vergabe}
  app-rueckgabe: {name: {de: "Rückgabe und Schaden", en: "Return and damage"}, parent: app-vergabe}
  app-uebersicht: {name: {de: "Übersicht des Fuhrparks", en: "Fleet overview"}, parent: app-vergabe}
  app-strafzettel: {name: {de: "Strafzettel bearbeiten", en: "Handle tickets"}, parent: fuhrpark-app}
  app-erfassen: {name: {de: "Erfassen", en: "Record"}, parent: app-strafzettel}
  app-fahrer: {name: {de: "Fahrer ermitteln", en: "Find the driver"}, parent: app-strafzettel}
  app-benennen: {name: {de: "Fahrer benennen und Frist", en: "Name the driver and deadline"}, parent: app-strafzettel}
  app-bussgeld: {name: {de: "Bußgeld abrechnen", en: "Settle the fine"}, parent: app-strafzettel}
  app-auswertung: {name: {de: "Tempoverstöße auswerten", en: "Evaluate speeding violations"}, parent: fuhrpark-app}
  app-monat: {name: {de: "Monatsauswertung", en: "Monthly evaluation"}, parent: app-auswertung}
  app-eigene: {name: {de: "Eigene Verstöße", en: "Own violations"}, parent: app-auswertung}
  app-schutzengel: {name: {de: "Schutzengel des Monats", en: "Guardian angel of the month"}, parent: app-auswertung}
  app-touren: {name: {de: "Kurieraufträge der Tour", en: "Courier orders of the route"}, parent: fuhrpark-app}
  app-hinweise: {name: {de: "Hinweise auf dem Smartphone", en: "Notices on the smartphone"}, parent: fuhrpark-app}
  kundenportal: {name: {de: "Kundenportal", en: "Customer portal"}}
  portal-konto: {name: {de: "Kundenkonto", en: "Customer account"}, parent: kundenportal}
  portal-auftrag: {name: {de: "Kurierfahrt beauftragen", en: "Order a courier trip"}, parent: kundenportal}
  portal-verfolgen: {name: {de: "Sendung verfolgen", en: "Track a shipment"}, parent: kundenportal}
  portal-rechnung: {name: {de: "Sammelrechnung", en: "Collective invoice"}, parent: kundenportal}
  portal-erstellen: {name: {de: "Erstellen und übergeben", en: "Create and hand over"}, parent: portal-rechnung}
  portal-pruefen: {name: {de: "Prüfen und freigeben", en: "Check and approve"}, parent: portal-rechnung}
  portal-bonus: {name: {de: "Treuebonus", en: "Loyalty bonus"}, parent: portal-rechnung}
---
The topics of the project (D453): hierarchical labels. An element names the key of its home topic in `home_topic` and further topics in `alternative_topics`; a topic names its parent in `parent`. `required` lists the types (or `type:kind`) whose elements need a home topic.
