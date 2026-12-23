---
# Settings of the demo project "Fuhrpark-App" (D37). Fictitious content, see README.md.
type: project_settings
framework: {repository: DOEBELING/ProReq, version: v1, current_version: 1.0.261223.22, applied_migrations: [2026-12-priority-scale, 2026-12-concern-states, 2026-12-type-model, 2026-12-merge-goal-rule, 2026-12-merge-requirement-flow, 2026-12-merge-use-case, 2026-12-merge-person-group-need, 2026-12-merge-concern-types, 2026-12-merge-event, 2026-12-person-accounts, 2026-12-link-model, 2026-12-requirement-level, 2026-12-events-pi-roam, 2026-12-trait-swot, 2026-12-homes-navigation, 2026-12-dod-dor-roles, 2026-12-requirement-subkind, 2026-12-element-files, 2026-12-milestone-fixed-date, 2026-12-order-milestone, 2026-12-home-topic, 2026-12-classification, 2026-12-free-status-transitions, 2026-12-ai-access-found-by-the-run, 2026-12-project-readme, 2026-12-maintenance-ai-communication, 2026-12-maintenance-settings-variables, 2026-12-cost-cap-removed, 2026-12-maintenance-secrets-environment, 2026-12-pull-request-workflow, 2026-12-semantic-search-retired, 2026-12-speaking-paths, 2026-12-folder-readmes, 2026-12-folder-names, 2026-12-translated-sentences, 2026-12-user-journey-type, 2026-12-maintenance-wording, 2026-12-test-case-steps, 2026-12-approving-needs-a-role, 2026-12-process-flows, 2026-12-weaknesses, 2026-12-people-as-elements, 2026-12-realization-flows, 2026-12-maintenance-source-authors]}
languages: {primary: de, secondary: [en]}
ai: {provider: anthropic, endpoint: default, access: api, api_key_secret: PROREQ_AI_API_KEY}
models:
  precheck: {id: claude-haiku-5-5}
  main: {id: claude-sonnet-5-5, effort: medium}
  plausibility: {id: claude-opus-5-5, effort: medium}
  translation: {id: claude-sonnet-5-5, effort: low}
model_names:
  claude-haiku-5-5: "Claude Haiku 5.5 <noreply@anthropic.com>"
  claude-opus-5-5: "Claude Opus 5.5 <noreply@anthropic.com>"
  claude-opus-5-6: "Claude Opus 5.6 <noreply@anthropic.com>"
  claude-sonnet-5-5: "Claude Sonnet 5.5 <noreply@anthropic.com>"
monthly_budget_usd: 40
adapters: {tickets: github, git_host: github, mirrors: []}
ticket_systems: [example-bleifuss/fuhrpark-konzept, example-bleifuss/fuhrpark-app]
ticket_conditions: {ready: {status: Ready}, done: {status: Done}}
code_repositories: [{repository: example-bleifuss/fuhrpark-app, branch: main, name: Fuhrpark-App}]
development_mode: sequential
corporate_design: {source: book/theme, lead: develop}
book_delivery: {method: pages, url: "https://demo.proreq.de/", protection: none, noindex: false, target: GitHub Pages mit eigener Domain}
first_project_lead: Clara Neumeier
bot_identity: {kind: github_app, app_id_variable: PROREQ_APP_ID, private_key_secret: PROREQ_APP_PRIVATE_KEY, identity: "Claude Opus 5.5 <noreply@anthropic.com>"}
translation_identity: "ProReq Übersetzung <translation@rautenfink.example>"
concept_branch: main
speaking_paths: true  # the files lie in de/<area>/<chapter>/ (D988 of ProReq); read only by the migration
four_eyes: true
ticket_short_forms: {APP: example-bleifuss/fuhrpark-app}
versions: [v1, v2]
current_release: v1
views: [iso29148]
baseline_names: date
implementation_part: from_code_comments
slices: {target_days: 3, warning_days: 5, max_days: 6, max_link_length: 6000, ticket_target: example-bleifuss/fuhrpark-app}
calendar: {region: DE-BY, local_holidays: [], time_zone: Europe/Berlin, releases: auto}
system_names: [Die Fuhrpark-App, Das Kundenportal]
---
# Projekteinstellungen

Die Einstellungen des Demo-Projekts „Fuhrpark-App“. ProReq liest den YAML-Kopf oben; jeder Schlüssel ist in der Vorlage `templates/project-settings.md` von ProReq erklärt.

- Das Projekt schreibt auf Deutsch und übersetzt das Buch ins Englische.
- `framework.version` nennt die Hauptlinie `v1` von ProReq, den neuesten grünen Stand. Neue Releases dieser Linie erreichen das Projekt ohne Pull Request (D250, D251, D447).
- Das Release `v1` ging im Oktober 2026 live; `v2` bringt die Monatsauswertung der Tempoverstöße.
- Mit `four_eyes: true` gibt eine Freigabe eigener Inhalte nur `pre_approved` (D83). Erst die Fachseite des Kunden gibt `approved`.
- Die Flows nennen die eigenen Systeme „Die Fuhrpark-App“ und „Das Kundenportal“ am Anfang eines Schritts.
