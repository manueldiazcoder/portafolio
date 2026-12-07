# 04 — Jira Setup

Everything below is configured once, in about two hours. After that, Jira should cost you less than five minutes a day.

**Project key:** `POR`
**Project type:** Team-managed → Scrum
**Sprint length:** 1 week

---

## 0. Fast path — 25 minutes, do this first

The rest of this document is reference material. This table is the whole job.

| # | Action | Time |
|---|---|---|
| 1 | Jira → Projects → Create project → Software development → Scrum → **Team-managed**. Name `Portfolio`, key `POR` | 2 min |
| 2 | Create the 14 epics. Paste the names from `05-backlog.md` (E0 through E13). Keep the `E#` prefix | 6 min |
| 3 | Import `../tools/jira-import/backlog.csv` with **two rows first**, then the rest | 8 min |
| 4 | Board settings: columns To Do / In Progress / In Review / Done, swimlanes by Epic, card layout showing points | 3 min |
| 5 | Save the five JQL filters from §8, and create the `Portfolio — Health` dashboard | 3 min |
| 6 | Create sprint `S01 — Foundation`, drag in P-010, P-011, P-012, P-013, P-040, P-050, P-051 (21 pts), press **Start sprint** | 3 min |

Then stop configuring and start building. Configuration debt is real, but so is configuration theater.

---

## 1. Create the project

1. Jira → **Projects** → **Create project**.
2. Choose **Software development** → **Scrum**.
3. Select **Team-managed** (simpler permissions, faster configuration, sufficient for a solo project).
4. Name: `Portfolio`. Key: `POR`.
5. Set the board to **Sprints** (not Kanban).

Why team-managed: you get an independent workflow, your own fields, and no admin dependencies. Company-managed is better when a team shares schemes; that is not this project.

---

## 2. Issue types

Keep the set small. Every extra type is a decision you have to make at 11 p.m.

| Type | Use for | Example |
|---|---|---|
| **Epic** | A body of work that produces an outcome | "E4 — Design System" |
| **Story** | A user-visible slice of value | "Visitor can download the resume from the hero" |
| **Task** | Internal work with no user-facing value | "Configure Lighthouse CI" |
| **Bug** | Something that was Done and is now broken | "Focus ring invisible on dark section" |
| **Spike** | Timeboxed investigation with a written output | "Compare scroll-driven animation approaches" |

Rename the default "Task" to "Tech task" if you want it to be obvious in the backlog. Do not add "Sub-task" unless a story genuinely has parallel workstreams; checklists inside the description are usually enough.

---

## 3. Workflow and board columns

### Statuses

| Status | Meaning | Entry rule |
|---|---|---|
| **To Do** | In the sprint, not started | Must meet Definition of Ready |
| **In Progress** | Actively being worked | Maximum 2 |
| **In Review** | Built, being verified against acceptance criteria | Maximum 2 |
| **Done** | Meets the Definition of Done | All checklist items true |

**Do not create a "Blocked" column.** Use the **Flag** feature instead. A blocked item is still in whatever status it was in, and flagging keeps it visible without inventing a graveyard column.

### Board columns

`To Do` → `In Progress` → `In Review` → `Done`

Enable **swimlanes by Epic** so you can see when three epics are open at once (which violates the one-epic-in-flight rule).

### Card layout

Show: **summary, story points, labels, flag**. Hide everything else. A card you cannot read at a glance is a card you will not maintain.

---

## 4. Fields

| Field | Type | Values | Why |
|---|---|---|---|
| Story Points | Number | 1, 2, 3, 5, 8, 13 | Forecasting |
| Priority | Default | Highest, High, Medium, Low, Lowest | Ordering when value is similar |
| Labels | Free text | See taxonomy below | Filtering and reporting |
| Components | Project components | Design, Frontend, Content, QA, Infra | Work-type distribution |
| Flag | Built-in | Blocked | Impediment visibility |
| Sprint | Built-in | `S0`…`S9` | Cadence |

### Custom fields worth adding

| Field | Type | Values | Why |
|---|---|---|---|
| **Value** | Number 1–5 | 5 = directly serves a key result | Forces honest ordering |
| **Confidence** | Select | Low / Medium / High | Flags estimates that need a spike |
| **Panel** | Select | Recruiter, Hiring Manager, Designer, Engineer, Psychologist, A11y, SEO, Copy | Which expert owns the acceptance criteria |
| **Evidence** | URL | Link to screenshot, PR, or measurement | Prevents "trust me, it's done" |

Skip custom fields you will not filter on. Every field is a tax paid at every transition.

### Label taxonomy

Use five prefixes, lowercase, hyphenated:

```
area:design      area:build       area:content    area:quality
type:signature   type:fix         type:spike      type:debt
panel:recruiter  panel:a11y       panel:seo
blocked:external blocked:decision
```

Rule: every issue gets **one `area:` label**. Everything else is optional.

---

## 5. Epics

Epics are outcomes, not folders. Create these twelve (details in `05-backlog.md`):

| Key | Epic | Outcome |
|---|---|---|
| E0 | Discovery & Strategy | Positioning, audience, and success metrics are decided |
| E1 | Brand & Visual Direction | A direction that could not be mistaken for a template |
| E2 | Content & Story | Copy that is specific, scannable, and evidence-based |
| E3 | Information Architecture | A visitor always knows where they are and what to do next |
| E4 | Design System | Tokens and components that make consistency cheap |
| E5 | Core Build | A deployable site with routing, content pipeline, and CI |
| E6 | Signature Interaction | One memorable moment that performs and degrades gracefully |
| E7 | Case Studies | Three deep, decision-led stories with outcomes |
| E8 | Accessibility | WCAG 2.2 AA with manual verification |
| E9 | Performance | Budgets met on a mid-range device |
| E10 | SEO & Analytics | Discoverable, measurable, privacy-respecting |
| E11 | Launch | Public, announced, monitored |
| E12 | Iteration | A post-launch loop driven by evidence |
| E13 | Recruiter Experience | The 90-second path works on a phone |

---

## 6. Sprint naming

```
S0 — Discovery
S1 — Foundation
S2 — First Slice
S3 — Case Study One
S4 — Signature
S5 — Case Studies Two & Three
S6 — Quality Pass
S7 — Launch Prep
S8 — Launch
```

Set the sprint **goal** in the sprint's description before you start. Jira shows it at the top of the backlog; that is the sentence you should be able to recite on Wednesday.

---

## 7. Backlog hygiene

| Cadence | Action |
|---|---|
| Daily | Move cards honestly, flag blockers |
| Wednesday | Refine the next sprint's top 8 items |
| Friday | Close the sprint, move unfinished work to the top of the backlog or delete it |
| Monthly | Archive or delete anything untouched for 60 days |

**Ordering rule:** the top of the backlog is ordered by (Value × Confidence) ÷ Effort, with one tiebreaker: does it de-risk the launch?

---

## 8. Reports and dashboards

Built-in reports on the board:

- **Velocity chart** — use it from Sprint 3 onward, never before.
- **Burndown** — tells you by Wednesday whether the sprint is realistic.
- **Cumulative flow** — reveals whether "In Review" is your bottleneck.
- **Control chart** — cycle time per issue.

Create one dashboard, `Portfolio — Health`, with four gadgets:

1. Sprint burndown
2. Velocity (last 5 sprints)
3. Pie chart: issues by Component
4. Filter results: `project = POR AND flag = Blocked`

Static filters to save:

```jql
# This sprint, not done
project = POR AND sprint in openSprints() AND status != Done ORDER BY rank ASC

# Ready to pull
project = POR AND status = "To Do" AND labels = "ready" ORDER BY rank ASC

# Escaped defects
project = POR AND issuetype = Bug AND labels = "escaped"

# Stale work in progress
project = POR AND status = "In Progress" AND updated < -3d

# Blocked
project = POR AND flagged = true
```

---

## 9. Automation rules

Jira automation runs on a monthly quota on the free plan, so keep rules few and cheap. Check your plan's limit before adding more.

| # | Trigger | Condition | Action |
|---|---|---|---|
| 1 | Issue transitioned to **Done** | Issue type = Story | Add label `shipped`, comment the acceptance-criteria checklist |
| 2 | Issue transitioned to **In Progress** | Status was To Do | Set `Sprint` if empty; comment the start date |
| 3 | Scheduled, daily 9:00 | Status = In Progress and updated < -3d | Add label `stale` and a comment asking for the next action |
| 4 | Issue created | Summary matches `^\[?SPIKE` or type = Spike | Set timebox reminder comment: 4 hours, written output required |
| 5 | Sprint completed | — | Create a task "Retro actions — S{n}" assigned to you, due Friday |
| 6 | Issue transitioned to **Review** | — | Add comment with the Definition of Done checklist |

Rule 1 is the important one. The rest are conveniences.

---

## 10. CSV import

`../tools/jira-import/backlog.csv` contains the initial backlog: 14 epic rows plus 77 stories (91 rows total).

Columns:

```
Summary, Issue Type, Epic Name, Epic Link, Description, Acceptance Criteria,
Story Points, Priority, Labels, Component
```

`Epic Name` is filled only on epic rows. `Epic Link` is filled only on child rows and references the epic's summary. Splitting the two avoids the classic single-column mapping failure.

Steps:

1. **Test with two rows first.** Field mapping differs between team-managed and company-managed projects, and undoing a failed import of 91 rows is tedious.
2. Jira → **Issues** → **Import issues from CSV** (or Project settings → Import).
3. Upload the file, choose delimiter `,`, encoding `UTF-8`.
4. Map: `Summary` → Summary, `Issue Type` → Issue Type, `Epic Name` → Epic Name, `Epic Link` → Epic Link, `Story Points` → Story point estimate, `Priority` → Priority, `Labels` → Labels, `Component` → Components.
5. Map `Description` to Description. Concatenate `Acceptance Criteria` into the same field if the importer supports it, or append it as a comment after import.
6. In team-managed projects the `Epic Name` field may not exist; epics use their summary as the name. Skip that mapping and let the `Epic Link` column do the linking.
7. Import in two passes: **epics first**, then children. This guarantees the links resolve.
8. Verify: open the backlog, confirm every story sits under an epic, has points, and has a `panel:` label where one is expected.

If epic linking fails, the workaround is fast: import stories without epics, then bulk-edit by label `epic:E4` and assign the epic in the backlog view.

---

## 11. Integrations

| Integration | Value | Setup |
|---|---|---|
| **GitHub** | Commits and PRs appear on the issue; branches auto-link | Jira → Apps → GitHub, connect the repo |
| **Docs** | Link `../README.md` and decision entries from the epic description | Paste the repo URL in the epic |
| **Calendar** | Sprint planning and review as recurring events | Add the Jira sprint dates to your calendar |

Branch naming convention, so Jira links automatically:

```
POR-42-signature-hero-transition
```

---

## 12. The five-minute daily routine

1. Open the board.
2. Move anything that changed status.
3. Flag anything blocked.
4. Read the sprint goal out loud.
5. Close the tab.

If you spend more than five minutes in Jira on a normal day, the configuration is wrong, not your discipline.
