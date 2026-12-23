---
type: people_and_roles
roles:
  project_lead:
    owns: [user_journey, use_case, flow, requirement, rule, person_group, external_system, assumption, occurrence, open_point, change_request, ai_rule, context_page, exploration, slice, goal, event, person, need, target_group, sales_positioning, key_message, communication_action]
    approves: all
    may_add_ideas: true
  customer_product_owner:
    titles: {de: "Product Owner des Kunden", en: "Customer product owner"}
    descriptions: {de: "Entscheidet auf der Seite des Kunden, was gebaut wird, und gibt die fachlichen Inhalte frei.", en: "Decides on the customer's side what is built and approves the business content."}
    supports: [user_journey, use_case, flow, requirement, rule]
    approves: [person, user_journey, use_case, flow, requirement, rule, goal, need, occurrence:business_problem, occurrence:business_opportunity, person_group, target_group, sales_positioning, key_message, communication_action, glossary_term, test_case, assumption, event:milestone, ai_rule]
    may_add_ideas: true
  stakeholder:
    supports: [flow:alternate, requirement, rule]
    approves: []
    may_add_ideas: false
  architect:
    owns: [realization, building_block, requirement:constraint, architecture_decision]
    approves: [user_journey, use_case, realization, building_block, requirement:constraint, architecture_decision, external_system, requirement:quality]
    may_add_ideas: true
  developer:
    owns: [glossary_term, test_case, slice]
    approves: [requirement:constraint, glossary_term, test_case, slice]
    may_add_ideas: true
people:
- name: Clara Neumeier
  element: 1101
  profile: https://github.com/example-cneumeier
  email: clara.neumeier@rautenfink.example
  accounts: {github: example-cneumeier, git_email: clara.neumeier@doebeling-projektbuero.example}
  roles: [project_lead]
  description: Projektleiterin und Requirements Engineer, Rautenfink Digital
- name: Admin
  element: 2213
  profile: https://github.com/ADoebeling
  accounts:
    github: [ADoebeling, {name: ADoebeling-AI, ai: true}]
    git_email: [A@Doebeling.de, {name: A.AI@doebeling.de, ai: true}]
  roles: [project_lead]
  description: Betreiber dieser Demo mit seinem eigenen und seinem KI-Konto. Er nimmt sie ab und darf den Wartungsmodus setzen, gehört aber nicht zum erfundenen Projektteam. Das KI-Konto pflegt die Demo in seinem Auftrag und gibt keine Inhalte frei; Freigaben entstehen nur in der Rolle der erfundenen Personen.
- name: Jonas Ebert
  profile: https://github.com/example-jebert
  email: jonas.ebert@rautenfink.example
  accounts: {github: example-jebert, git_email: jonas.ebert@doebeling-projektbuero.example}
  roles: [architect]
  element: 1102
  description: Software-Architekt, Rautenfink Digital
- name: Mira Haas
  profile: https://github.com/example-mhaas
  email: mira.haas@rautenfink.example
  accounts: {github: example-mhaas, git_email: mira.haas@doebeling-projektbuero.example}
  roles: [developer]
  element: 1103
  description: App-Entwicklerin, Rautenfink Digital
- name: Timo Brandl
  profile: https://github.com/example-tbrandl
  email: timo.brandl@rautenfink.example
  accounts: {github: example-tbrandl, git_email: timo.brandl@doebeling-projektbuero.example}
  roles: [developer]
  element: 1104
  description: Tester und Entwickler, Rautenfink Digital
- name: Petra Wendel
  element: 1106
  profile: https://github.com/example-pwendel
  email: petra.wendel@kurierdienst-bleifuss.example
  accounts: {github: example-pwendel}
  roles: [customer_product_owner]
  description: Fuhrparkleiterin des Kurierdienstes Bleifuß, Product Owner auf Kundenseite
- name: Heiko Bleifuß
  element: 1105
  profile: https://github.com/example-hbleifuss
  email: heiko.bleifuss@kurierdienst-bleifuss.example
  accounts: {github: example-hbleifuss}
  roles: [stakeholder]
  description: Geschäftsführer des Kurierdienstes Bleifuß, Auftraggeber
- name: Felix Rademacher
  element: 1111
  profile: https://github.com/example-frademacher
  email: felix.rademacher@kurierdienst-bleifuss.example
  accounts: {github: example-frademacher}
  roles: [stakeholder]
  description: IT und DevOps des Kurierdienstes, betreibt die CI/CD-Pipeline
- name: Uwe Kessler
  element: 1110
  profile: https://github.com/example-ukessler
  email: uwe.kessler@kurierdienst-bleifuss.example
  accounts: {github: example-ukessler}
  roles: [stakeholder]
  description: Vorsitzender des Betriebsrats des Kurierdienstes
- name: Miriam Sauer
  element: 1112
  profile: https://github.com/example-msauer
  email: miriam.sauer@datenschutz-sauer.example
  accounts: {github: example-msauer}
  roles: [stakeholder]
  description: Externe Datenschutzbeauftragte des Kurierdienstes
---
# Personen und Rollen

Die Personen des Demo-Projekts und was ihre Rollen dürfen. Alle Namen, Adressen und Konten sind erfunden, bis auf die Person „Admin“: Das ist der Betreiber dieser Demo mit seinen zwei Konten, einem eigenen und einem KI-Konto. Beide pflegen die Demo und haben dafür die Rechte der Projektleitung.

Clara Neumeier leitet das Projekt bei der Agentur Rautenfink Digital. Jonas Ebert verantwortet die Architektur, Mira Haas und Timo Brandl bauen und testen die App. Petra Wendel ist auf Seite des Kurierdienstes Bleifuß die Product Owner: Sie gibt die fachlichen Inhalte frei. Heiko Bleifuß, Felix Rademacher, Uwe Kessler und Miriam Sauer bringen als Stakeholder ihre Sicht ein.

- Die Rolle `customer_product_owner` gibt es nur in diesem Projekt. Sie gibt fachliche Inhalte frei und unterstützt die Projektleitung bei Abläufen und Anforderungen.
- Mit `four_eyes: true` braucht `approved` die Freigabe einer zweiten Person (D83).
