# Portfolio OS

[![CI](https://github.com/manueldiazcoder/portafolio/actions/workflows/ci.yml/badge.svg)](https://github.com/manueldiazcoder/portafolio/actions/workflows/ci.yml)

> **Español:** [README.es.md](README.es.md)

A documentation-first plan for building a portfolio that stands out for **design, experience, and features**.

**Method:** Scrum, adapted for a solo builder, executed in **Jira**.
**Reviewers:** a standing expert panel (recruiter, hiring manager, product designer, design engineer, psychologist, accessibility specialist, SEO/analytics, copywriter).

**The rule of this repo:** the docs are the source of truth, Jira is the execution layer, and every sprint ends with evidence you can point at.

---

## Status — 2026-12-04

| Field | Value |
|---|---|
| Phase | **Sprint 1 — Foundation (active)** |
| Sprint length | 1 week (Mon → Fri) |
| Sprint 1 window | Mon 2026-11-16 → **Fri 2026-12-11 18:00** (end date extended 2026-12-04) |
| Capacity | 20 points per sprint (40 h/week) |
| Sprint 1 progress | **2 of 7 stories done** · 0 in progress · 15 points remaining |
| Jira project key | `POR` — 91 issues (14 epics + 77 items, 221 pts), board verified 2026-11-15 |
| Content language | **English** — ADR-010 (2026-12-06), supersedes ADR-009 |

### Where we are

| Sprint | Focus | Status |
|---|---|---|
| **S0** | Discovery: positioning, audience, requirements, stack | 🟡 in progress |
| S1 | Foundation: type, color, tokens, repo, deploy | ⬜ next |
| S2 | First slice: hero, work index, one real case study | ⬜ |
| S3 | Case study depth: decisions, metrics, reflection | ⬜ |
| S4 | Signature interaction | ⬜ |
| S5 | Recruiter path and content polish | ⬜ |
| S6 | Quality pass: accessibility and performance | ⬜ |
| S7 | Launch prep: SEO, analytics, cross-browser | ⬜ |
| S8 | Launch | ⬜ |
| S9 | Buffer, then v1.1 | ⬜ |

### Approvals

| # | Decision | Status |
|---|---|---|
| 1 | The message | ⬜ pending (headline parked, see below) |
| 2 | The audience | ⬜ pending |
| 3 | Technology | ✅ Next.js, SSR available per route |
| 4 | Quality bar | ⬜ pending |
| 5 | Rhythm | ✅ One-week sprints |

### Next action

**POR-44** — preview and production deploys (3 pts). The roadmap had it on Tuesday the 8th, but POR-43 closed on Friday the 4th, so it can move to Monday the 7th and build buffer for **POR-23** (5 pts), the riskiest story in the sprint, on Wednesday. Defect history in `sprints/jira-board-verification.md`.

> **Note:** the homepage headline is story **P-020**, scheduled for Sprint 2. It is parked on purpose. It is easier to write once the case studies exist and there is proof to point at.

---

## Read in this order

| # | Document | What it answers | Update cadence |
|---|---|---|---|
| 1 | [`00-project-charter.md`](00-project-charter.md) | Why this exists, what "done" means, what is out of scope | Once, then at each phase change |
| 2 | [`01-product-vision.md`](01-product-vision.md) | Who it is for, what makes it different, what it will never be | Once, revisited in Sprint 0 |
| 3 | [`02-expert-panel.md`](02-expert-panel.md) | What each expert judges in the first 30 seconds, and their red flags | Reference during reviews |
| 4 | [`15-requirements.md`](15-requirements.md) | What the five experts require, where they conflict, and how it is resolved | Signed once, amended at refinement |
| 5 | [`03-scrum-playbook.md`](03-scrum-playbook.md) | How Scrum actually runs on a one-person project | Reference every sprint |
| 6 | [`04-jira-setup.md`](04-jira-setup.md) | Exact Jira configuration, JQL, automation, CSV import | Once, then when the workflow hurts |
| 7 | [`05-backlog.md`](05-backlog.md) | Epics, user stories, acceptance criteria, estimates | Every refinement session |
| 8 | [`06-roadmap.md`](06-roadmap.md) | Sprint-by-sprint plan and release strategy | Every sprint planning |
| 9 | [`07-definition-of-done.md`](07-definition-of-done.md) | The quality gates nothing ships without | Reference during reviews |
| 10 | [`08-metrics-and-experiments.md`](08-metrics-and-experiments.md) | How you will know it works, and what you will test | Monthly after launch |
| 11 | [`09-risk-register.md`](09-risk-register.md) | What can derail this, and the trigger for each mitigation | Every review |
| 12 | [`10-decision-log.md`](10-decision-log.md) | Why choices were made, in one page each | When a decision is made |
| 13 | [`11-content-templates.md`](11-content-templates.md) | Case study, About, and resume-alignment formats | When writing content |
| 14 | [`12-design-brief.md`](12-design-brief.md) | Visual principles, motion rules, and the "wow budget" | Sprint 0, then frozen for v1 |
| 15 | [`14-engineering-plan.md`](14-engineering-plan.md) | Stack, repo structure, content model, budgets, test strategy | Sprint 1 |
| 16 | [`sprints/sprint-0.md`](sprints/sprint-0.md) | Day-by-day plan for the sprint you are in right now | Daily |
| 17 | [`13-fact-base.md`](13-fact-base.md) | Every fact the site claims, and the source for each | When a fact changes |
| 18 | [`jira-import/backlog.csv`](jira-import/backlog.csv) | Importable backlog for Jira | Regenerated from `05-backlog.md` |

---

## How to use this in practice

1. **Monday, 9:00 — Sprint planning (60–90 min).** Pick the stories that fit the sprint goal. Move them from Backlog to Selected in Jira. Write the sprint goal in one sentence.
2. **Daily, 5–10 min.** Answer three questions in Jira comments or a note: what moved, what is blocked, what is next.
3. **Wednesday — Refinement (45 min).** Groom the next sprint. Nothing enters a sprint without meeting the Definition of Ready.
4. **Friday — Review + Retro (60 min).** Demo the increment to yourself, run the expert panel checklist, log decisions, then inspect the process and pick one improvement.
5. **Any day — Decision.** If it costs more than a day of work or is hard to reverse, write an entry in `10-decision-log.md` before building it.

---

## Placeholder legend

| Marker | Meaning |
|---|---|
| `[TBD]` | Deliberate gap. Fill during Sprint 0. |
| `[YOUR NAME]` | Personal fact not yet captured. |
| `⚠️ ASSUMPTION` | Something treated as true until validated. Revisit in refinement. |

Search for `[TBD]` before every sprint planning; an unresolved one in a story means the story is not Ready.

---

## Definition of "special" (one paragraph)

A portfolio is special when a stranger can (1) tell who you are in under 10 seconds, (2) see three pieces of work with real decisions and measurable outcomes, and (3) feel that the craft of the site itself is evidence of the skill being claimed. **Design**, **experience**, and **features** are not three separate tracks — they are three ways of proving the same claim. That is why this plan has one signature interaction budget, three deep case studies, and a hard accessibility and performance floor.
