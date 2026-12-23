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
  fuhrpark-app: {name: {de: "Fuhrpark-App", en: "Fleet App"}}
  app-konto: {name: {de: "Benutzerkonto", en: "User account"}, parent: fuhrpark-app}
  kundenportal: {name: {de: "Kundenportal", en: "Customer portal"}}
  portal-konto: {name: {de: "Kundenkonto", en: "Customer account"}, parent: kundenportal}
  portal-rechnung: {name: {de: "Sammelrechnung", en: "Collective invoice"}, parent: kundenportal}
---
The topics of the project (D453): hierarchical labels. An element names the key of its home topic in `home_topic` and further topics in `alternative_topics`; a topic names its parent in `parent`. `required` lists the types (or `type:kind`) whose elements need a home topic.
