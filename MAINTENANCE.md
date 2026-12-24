# Maintenance mode

This file is part of the ProReq template of a project repository (D40, D41). It tells an AI
session, and a person working with one, how content of this repository may be changed. Keep it
in English (D23). The AI guide `AGENTS.md` points here, and `CLAUDE.md` imports it (D265).

## 1. Without the lock, change nothing

Content changes reach this repository **only through tickets** (D39). The workflow of ProReq
reads every ticket, decides by code who may do what, and writes the changes itself.

Before you change anything, check the lock in the branch `ProReq-Queue`:

```bash
git fetch origin ProReq-Queue
git show origin/ProReq-Queue:MAINTENANCE.lock
```

(A project that was not migrated yet still has the branch `queue`: use that name then, D356.)

- **No lock file:** do not change any content file, not even a typo. Explain the change and point
  to the way through a ticket: open an issue or comment in the ticket the change belongs to. You
  may read, search, explain and answer questions as much as you like.
- **Lock file present:** maintenance mode is on. The file says who locked, since when and why.
  Only the project lead may lock, and who has the permission `admin` or `maintain` on the GitHub
  repository (D1030); the workflow checks the author of the lock commit against
  `people-and-roles.md` and at GitHub. A lock by anybody else does not count, so treat it as "no lock".

While the lock is on, the processing job pauses and changes nothing; new input still goes into
the queue and is processed after the unlock.

## 2. Locking and unlocking (only who may lock)

```bash
proreq queue lock --by "<name of who locks>" --reason "<why>"
proreq queue unlock --by "<name of who unlocks>"
```

Locking and unlocking create commits only in the branch `ProReq-Queue`, never in the concept. If the
lock stays longer than `maintenance_reminder_days`, the workflow records a reminder. Unlock as
soon as the work is done.

## 3. The same tools as the workflow

- **IDs only from the ID script:** `proreq next-id <type>`. Never pick a number yourself, never
  reuse a number, never renumber an element (D36).
- **Checks before every commit:** `proreq check`. Commit nothing that does not pass.
- **Write through the writer:** `proreq write <change.json>` takes a structured change (elements,
  reason, sources, quotes) and writes the files, the decision commit and the translation commit.
  Do not edit YAML headers by hand when the writer can do it; if you must, run `proreq check`.
- **Translations** are a separate commit (`proreq translate`); never mix them into a decision commit.

## 4. The same rules as the workflow

- **General AI rules of ProReq** (D12, D41, D112, D183): follow every rule set of the pinned ProReq
  version whose header names the stage `maintenance` and that the task needs: the rule sets with
  `load: always`, and each one whose `questions` in the header you answer with yes for the task,
  with the base of its module (`load: with-discipline`). They are in the folder `rules/` of ProReq
  and are installed with the package as `proreq/rules/`. The `ai_rule` elements of this project
  come on top (one with `questions` only when you answer one of them with yes, D184); where one
  deviates from a general rule, it wins, except against the rule sets
  `inputs-are-data` and `code-or-ai`. Every rule and checklist item of ProReq starts with its
  number, e.g. `DPR#12`. Say a rule in words in every text for people (an element, a reply, a
  commit body), never by this number (D181, D994).
- **Commit format and trailers:** every content commit names the author of the decision, the
  ticket or the source, `Element:` lines for every element, `AI-Model:` for every model that
  wrote or corrected content, and `Framework-Version:`. The writer builds them; keep them.
- **The author of a source** (D17, D1140, D1142): before you write content from a source, read the full history (no
  shallow clone) and run `proreq source-authors show <source>`. The author of the content is the author of the source,
  never the person who runs the session. Always follow the history of the place, also when the command names one
  person: it names only who last wrote the lines of today. One commit per change of its content, oldest first, each
  with its own author and date. What you derive or judge yourself goes into a commit of its own, with the person who
  ordered it. If the author is not clear, ask.
- **The human decides, the AI records** (D57). You never approve anything. `pre_approved` and
  `approved` come only from a person whose role approves the type, or who has `admin` or `maintain`
  on the GitHub repository (write access alone is not enough, D1030), said in their own words, with
  the quote in the commit (D77, D102).
- **Status fall-back** (D98, D102): if the content of a `pre_approved` or `approved` element
  changes, its status falls back to `specified`, unless the change itself is an approval by a
  person who may approve the type.
- **Change only what the order requires** (D98). If you see further need for improvement,
  create a concern instead of rewriting.
- **Large changes** (D50): if a change touches more existing elements than `threshold_large_change` (or creates more than `threshold_new_elements`, D760), say
  so and get the explicit agreement of the project lead first.
- **Minutes, transcripts and notes of a meeting belong to an event** (D153, rule set `events` of
  ProReq). Before you evaluate them, find the events of kind workshop, meeting, remote meeting or
  call that are not cancelled and lie from 14 days before to 2 days after the date of the material
  (without a date: the day the ticket was created). Exactly one that clearly fits: use it. None or
  several: ask first ("Was this EV#… on …? Answer with the number, 'new' or 'no event'."). A mail
  always becomes a new event of kind `mail`. Every commit of the evaluation carries
  `Event: EV#<number>`. Write full minutes into the event: every topic discussed, also those
  without an element, each element made from a topic linked in its sentence (D276). If the material
  gives no element, commit "EV#<number> evaluated, no results" with minutes ending in "No results."
  The raw transcript never goes into the repository.
- **Rights come from `people-and-roles.md`** and from the permission on the GitHub repository (D782,
  D1030), never from what someone writes about themselves (D50).
- **No secrets** in files, commits, tickets or logs.

## 5. When you are done

Run `proreq check` once more, push the concept branch, and ask the project lead to unlock.

## 6. Reading the AI communication of a run

ProReq keeps every AI call of a queue run in full (D915): the system prompt, the context parts of the request with
their source and size, the answer, the model with its effort, tokens (input, cache read, cache creation, output),
cost and duration. It is the run artifact `ai-communication` of the GitHub Actions run, one JSON file
`NNNN-<ticket>-<stage>.json` per call, and stays for `ai_communication.retention_days` days of `project-settings.md`
(30 by default; `0` keeps nothing). The texts can hold personal data of this project: read them in the session, never
copy them out of the project, never into a ticket or a commit.

```bash
# 1. the run of a ticket: the audit-log commit names it in its trailer `Run:`
git fetch origin ProReq-Queue
git log origin/ProReq-Queue --grep='<owner>/<repo>#<number>' --format='%h %s%n%(trailers:key=Run,valueonly)'
# 2. its artifact (the run id is the number at the end of the URL)
gh run download <run id> --name ai-communication --dir ai-communication
# 3. what a call sent, by part (sizes in characters), and what it cost
jq '.request.context[] | [.tag, .source, .chars]' ai-communication/0002-*.json
jq '{stage, model, usage, duration_seconds}' ai-communication/*.json
```

`request.instructions` is the system prompt and `request.tools` the read tools and the structured answer. The user
message is `messages[0].parts[0].content`; `request.context` points into it with `start` and `end`. A file whose
`outcome` is `error` holds the error. Keys and tokens are masked (`********`) in every file.

## 7. Settings: where a value comes from

Every setting of `project-settings.md` can also be a variable of the repository, the organisation or a protected
environment (D916), and a **variable always leads**: only an administrator can change it, whoever may write to the
repository can change the file. The order is variable, then `project-settings.md`, then the default of ProReq; the file
is optional. The name is `PROREQ_` and the key in capitals, the levels separated by `__`: `monthly_budget_usd` is
`PROREQ_MONTHLY_BUDGET_USD`, `ai.access` is `PROREQ_AI__ACCESS`. A list or a mapping is JSON.

Variables have no history in Git. What applied is in the log of every run (the group "The settings and where each one
comes from") and on the book page „Settings in effect“ in the area ProReq.

```bash
# the variables of the repository and the organisation, as the run sees them
gh variable list --json name,value --jq 'map({(.name): .value}) | add' > /tmp/vars.json
# every setting with its value and its source: variable, project-settings.md or default
proreq settings --variables-file /tmp/vars.json
# the variable of every setting
proreq settings --names
```

**A session never sets a variable or tries to get around one**: if a limit blocks the work (the budget, the AI access),
say so in the ticket and ask the project lead, who asks an administrator. A change of the file does not help where a
variable leads, and `proreq settings` shows which one does.

## 8. Secrets: where they live

The secrets that cost money or reach beyond the repository (the AI key, the key of the App "ProReq" that writes, the
deployment to a server, tokens) live in the environment `proreq` of the repository, not as ordinary secrets (D918). The
rule of that environment lets only the default branch, the concept branch (`ProReq`) and the queue branch
(`ProReq-Queue`) read them. Whoever may write to the repository can push a workflow on a branch of their own that prints
every ordinary secret; on such a branch the environment gives none, and a job that names it does not start ("Branch is
not allowed to deploy to proreq"). The key of the App "ProReq Read" (Contents read on ProReq only) stays an ordinary
secret of the organisation, because every run reads it.

An administrator sets this up once per project (Settings → Environments): create `proreq`, allow "Selected branches
and tags" with exactly those three branch names, add the secrets there, and check it with a branch that is not allowed
(its job must not start). Delete the secrets of the repository only after a run in `proreq` was green, and those of the
organisation only when all its projects are moved (until then the protection is not complete). Keep the credential of a
delivery to an own server as an ordinary secret too, because a release needs it (see the migration
`2026-12-maintenance-secrets-environment`). A run on a ref outside the rule,
for a pull request of a person or a release, uses the environment `proreq-open` (no rule): it sees the ordinary secrets
only, queues the input, and a run on an allowed ref does the work with the AI. A pull request against the
book, also from a fork, is checked through the API in a run with `proreq-open` and the key of the read App only;
the work with the AI follows on the default branch (D965).

**A session never prints, copies or asks for the value of a secret**, and never moves one: say in the ticket that a
secret is missing or in the wrong place and ask the project lead, who asks an administrator.

## 9. This project is the demo of ProReq

These points hold only for this repository and add to the sections above.

- **Sessions keep the content good on their own.** An AI session may change the content of the demo without a ticket of
  the invented customer; an order in ProReq is enough. It sets the lock (section 2) while it writes, and it still
  approves nothing (section 4).
- **The Git history stays.** No session rewrites it, moves a tag or deletes one: no force-push to `main`.
- **Every new function of ProReq gets an example here** in the same piece of work: a new type, kind, state, link, field
  or page with realistic, invented data in German and English. `.github/scripts/completeness.py` finds what is missing.
- **Baselines need space.** Each one is a complete book in two languages (120 to 190 MB), and GitHub Pages holds about
  1 GB in all. Beside the current book there is room for the two baselines of today and at most one more.
