---
type: people_and_roles
roles:
  project_lead:
    owns: [user_journey, use_case, supporting_use_case, basic_flow, alternate_flow, requirement, system_requirement, business_rule, actor, external_system, assumption, concern, ai_rule, context_page, exploration, slice, goal, working_agreement, business_process, milestone, event, person, person_group, need, motive, target_group, sales_positioning, communication_goal, key_message, communication_action, brand_rule]
    approves: all
    may_add_ideas: true
  customer_product_owner:
    supports: [user_journey, use_case, basic_flow, alternate_flow, requirement, system_requirement, business_rule, business_process, brand_rule]
    approves: [person, user_journey, use_case, supporting_use_case, basic_flow, alternate_flow, requirement, system_requirement, business_rule, business_process, goal, need, motive, person_group, target_group, sales_positioning, communication_goal, key_message, communication_action, brand_rule, glossary_term, test_case, assumption, milestone, working_agreement, ai_rule]
    may_add_ideas: true
  stakeholder:
    supports: [alternate_flow, requirement, system_requirement, business_rule]
    approves: []
    may_add_ideas: false
  architect:
    owns: [realization, building_block, technical_rule, architecture_decision]
    approves: [use_case, supporting_use_case, realization, building_block, technical_rule, architecture_decision, external_system, system_requirement]
    may_add_ideas: true
  developer:
    owns: [glossary_term, test_case, slice]
    approves: [technical_rule, glossary_term, test_case, slice]
    may_add_ideas: true
people:
- name: Clara Neumeier
  profile: https://github.com/example-cneumeier
  email: clara.neumeier@doebeling-projektbuero.example
  accounts: {github: example-cneumeier}
  roles: [project_lead]
  description: Projektleiterin und Requirements Engineer, DÖBELING Projektbüro
- name: ProReq-Testkonto
  profile: https://github.com/ADoebeling-AI
  accounts: {github: ADoebeling-AI}
  roles: [project_lead]
  description: Testkonto für die Prüfung der Verarbeitung von Input (DOEBELING/ProReq#245); wird danach entfernt
- name: Jonas Ebert
  profile: https://github.com/example-jebert
  email: jonas.ebert@doebeling-projektbuero.example
  accounts: {github: example-jebert}
  roles: [architect]
  description: Software-Architekt, DÖBELING Projektbüro
- name: Mira Haas
  profile: https://github.com/example-mhaas
  email: mira.haas@doebeling-projektbuero.example
  accounts: {github: example-mhaas}
  roles: [developer]
  description: App-Entwicklerin, DÖBELING Projektbüro
- name: Timo Brandl
  profile: https://github.com/example-tbrandl
  email: timo.brandl@doebeling-projektbuero.example
  accounts: {github: example-tbrandl}
  roles: [developer]
  description: Tester und Entwickler, DÖBELING Projektbüro
- name: Petra Wendel
  profile: https://github.com/example-pwendel
  email: petra.wendel@kurierdienst-bleifuss.example
  accounts: {github: example-pwendel}
  roles: [customer_product_owner]
  description: Fuhrparkleiterin des Kurierdienstes Bleifuß, Product Owner auf Kundenseite
- name: Heiko Bleifuß
  profile: https://github.com/example-hbleifuss
  email: heiko.bleifuss@kurierdienst-bleifuss.example
  accounts: {github: example-hbleifuss}
  roles: [stakeholder]
  description: Geschäftsführer des Kurierdienstes Bleifuß, Auftraggeber
- name: Felix Rademacher
  profile: https://github.com/example-frademacher
  email: felix.rademacher@kurierdienst-bleifuss.example
  accounts: {github: example-frademacher}
  roles: [stakeholder]
  description: IT und DevOps des Kurierdienstes, betreibt die CI/CD-Pipeline
- name: Uwe Kessler
  profile: https://github.com/example-ukessler
  email: uwe.kessler@kurierdienst-bleifuss.example
  accounts: {github: example-ukessler}
  roles: [stakeholder]
  description: Vorsitzender des Betriebsrats des Kurierdienstes
- name: Miriam Sauer
  profile: https://github.com/example-msauer
  email: miriam.sauer@datenschutz-sauer.example
  accounts: {github: example-msauer}
  roles: [stakeholder]
  description: Externe Datenschutzbeauftragte des Kurierdienstes
---
# Personen und Rollen

Die Personen des Demo-Projekts und was ihre Rollen dürfen. Alle Namen, Adressen und Konten sind erfunden.

Clara Neumeier leitet das Projekt beim DÖBELING Projektbüro. Jonas Ebert verantwortet die Architektur, Mira Haas und Timo Brandl bauen und testen die App. Petra Wendel ist auf Seite des Kurierdienstes Bleifuß die Product Owner: Sie gibt die fachlichen Inhalte frei. Heiko Bleifuß, Felix Rademacher, Uwe Kessler und Miriam Sauer bringen als Stakeholder ihre Sicht ein.

- Die Rolle `customer_product_owner` gibt es nur in diesem Projekt. Sie gibt fachliche Inhalte frei und unterstützt die Projektleitung bei Abläufen und Anforderungen.
- Mit `four_eyes: true` braucht `approved` die Freigabe einer zweiten Person (D83).
