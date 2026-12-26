# Demo: Fleet App for the Kurierdienst Bleifuß

A complete, **fictitious** sample project of [ProReq](https://github.com/DOEBELING/ProReq): the concept of a mobile
app that shows which vehicle is booked or reserved by whom right now, assigns every ticket by photo to the driver at the
time of the offence, and evaluates the speeding violations of the month in a fair way.

**The book:** <https://demo.proreq.de/> (German and English)

> All people, companies, products, tickets and links in this repository are invented, also the courier service and the
> agency Rautenfink Digital that builds the app. Any likeness to real courier services and their lead feet ("Bleifuß") is
> pure chance. Only the operator of the demo is real: DÖBELING Projektbüro, which develops ProReq, with the accounts
> `ADoebeling` and `ADoebeling-AI`.

**Where to start:** the page "Überblick" of the book leads through one story, page by page: how the wish for a public
ranking of the fastest drivers became a requirement that can be tested.

## What the demo shows

| Area | Content |
|---|---|
| 1 Project profile | project in brief, mission and vision, Product Goal, project goals, scope, milestones, versions |
| 2 Project management | Scrum, working agreements, slices, concerns (assessed risks, open points, change requests, opportunities), risk matrix, calendar |
| 3 Communication strategy | after Hartleben: need owners, needs, motives, target groups, positioning, goals, key messages, actions |
| 4 Corporate identity | brand, logo, colours, tone, brand rules |
| 5 Business processes | after BABOK: as-is and to-be processes, business rules, business objects, business goals |
| 6 User journeys | after Use-Case 3.0: journeys, use cases, flows, requirements, test cases |
| 7 Architecture | after arc42: building blocks, decisions, technical rules, privacy and security concept, CI/CD |
| 8 Tender and performance specification | after VDI 2519: system requirements, interfaces, quality, operation and acceptance |
| 9–11 | test report, implementation, glossary, AI rules, market research and legal framework |

The Git history tells how the concept grew from February to May 2026: workshops, AI evaluations with the trailer
`AI-Model`, four-eyes approvals (also "self-approved", D83), and the implementation status from the code from
September 2026. The content is written in German; the English book comes from the gettext translation in `locales/en/`.

## Layout

A ProReq project made from `templates/new-project`: `project-settings.md`, `people-and-roles.md`,
`de/<area>/<chapter>/` (one element per file, and the context pages, in folders named like the chapters of the book),
`context/corporate-identity/` (brand files), `explorations/`, `locales/en/` (translation) and the workflow
file `.github/workflows/proreq.yml` of the template.

The template of a new project calls the stable entry `entry.yml@entry` of ProReq. This public demo cannot do that
while ProReq is a private repository, so its own workflow `book.yml` installs ProReq, builds the book in
German and English on a GitHub-hosted runner and delivers it with GitHub Pages. `proreq.yml` stays in the
repository but is disabled until ProReq is public.

`test-results.json` stands in for the results that the test pipeline of the customer would deliver (invented as well):
25 test cases passed, 2 failed, 5 not run. The test report of the book reads it.

**Baselines.** A baseline is a Git tag whose name is a date (`2026-12-13`, a second one on the same day
`2026-12-13.2`), as the setting `baseline_names` says (ProReq D79). `book.yml` builds the book of each tag once
(German and English, without the part "Project management") and delivers it frozen under `https://demo.proreq.de/baselines/<tag>/`;
the menu "Stand" in the head leads to the page "Baselines" that lists them. The frozen books are kept in the cache of
the workflow and are built again from their tag only when the cache has lost them (`.github/scripts/baselines.py`).
Before that, `proreq migrate` brings a temporary copy of the tag to the format of the current ProReq; the tag stays.
A new tag shows in the next run: push to `main`, the daily run, or a manual start of the workflow on `main`.

**Only the default.** The demo shows ProReq exactly as a new project gets it: no root chapter page, no own areas or
chapters, no own schema. Every context page fills a place of the standard navigation and is named after it.
`.github/scripts/default_only.py` checks this before every build and stops the build if anything deviates; the AI rule
CX#1883 tells the AI workflow the same.

**Complete.** Every element type, kind, state, link type and standard view of ProReq has an example here.
`completeness.yml` checks this without AI on every pull request and after every release of ProReq
(`.github/scripts/completeness.py`). Subkinds without an example are only hints. What does not fit the story stands
with its reason in `.github/completeness.yml`; the list `known` in the same file holds the gaps that are still to be
filled and only shrinks.
