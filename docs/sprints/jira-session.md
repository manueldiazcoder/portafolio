# Jira Session — 25 Minutes

Do this in one sitting. Do not stop to customize anything. The board exists to hold work, not to be admired.

**Have open:** this file, `../../tools/jira-import/backlog.csv`, and Jira in a browser tab.

---

## Step 1 · Create the project (2 min)

1. Jira → **Projects** → **Create project**
2. Choose **Software development** → **Scrum**
3. Select **Team-managed**
4. Name: `Portfolio`
5. Key: `POR`
6. Create

**Checkpoint:** you land on an empty board with a Backlog and a Sprint.

---

## Step 2 · Create the 14 epics (6 min)

Create → Epic. Paste one name per epic. Keep the `E#` prefix exactly, because the CSV references it.

```
E0 Discovery & Strategy
E1 Brand & Visual Direction
E2 Content & Story
E3 Information Architecture
E4 Design System
E5 Core Build
E6 Signature Interaction
E7 Case Studies
E8 Accessibility
E9 Performance
E10 SEO & Analytics
E11 Launch
E12 Iteration
E13 Recruiter Experience
```

**Checkpoint:** 14 epics in the Backlog, no stories yet.

---

## Step 3 · Import the stories (8 min)

1. **Test first:** create a CSV with only the header and two rows from `../../tools/jira-import/backlog.csv`. Import it. Confirm the epic link and the story points land correctly.
2. If the test works: Issues → **Import issues from CSV** → upload the full file.
3. Encoding `UTF-8`, delimiter `,`.
4. Map:
   - `Summary` → Summary
   - `Issue Type` → Issue Type
   - `Epic Link` → Epic Link
   - `Story Points` → Story point estimate
   - `Priority` → Priority
   - `Labels` → Labels
   - `Component` → Components
   - `Description` → Description
5. Import. Then delete the two test issues.

**If story points do not appear:** Project settings → Features → Estimation → enable **Story points**.

**If epic links fail:** import the 14 epics first (they already exist), then re-import with `Epic Link` mapped. As a fallback, bulk-edit by label.

**Checkpoint:** 77 stories in the Backlog, each under an epic, each with points.

---

## Step 4 · Board settings (3 min)

1. Columns: **To Do · In Progress · In Review · Done**
2. Swimlanes: **by Epic**
3. Card layout: show **summary, story points, labels, flag**
4. Estimation: **Story points**

**Checkpoint:** the board reads at a glance without opening a card.

---

## Step 5 · Save the five filters (3 min)

Filters → Save as:

```jql
# This sprint, still open
project = POR AND sprint in openSprints() AND status != Done ORDER BY rank ASC

# Ready to pull next
project = POR AND status = "To Do" AND labels = "ready" ORDER BY rank ASC

# Blocked
project = POR AND flagged = true

# Stale work in progress
project = POR AND status = "In Progress" AND updated < -3d

# Escaped defects
project = POR AND issuetype = Bug AND labels = "escaped"
```

---

## Step 6 · Create Sprint 1 (3 min)

Backlog → **Create sprint**. Name it:

```
S01 — Foundation
```

Sprint goal, in the description:

> A page exists with the final typography, color, and layout system.

Add these 7 stories by searching their summary:

| Story | Points |
|---|---|
| Define brand attributes and references | 3 |
| Produce two visual directions | 5 |
| Select typography with licensing check | 2 |
| Build accessible color tokens | 3 |
| Define spacing and layout tokens | 2 |
| Set up repository with lint and CI | 3 |
| Configure preview and production deploys | 3 |

**Total: 21 points.**

---

## Step 7 · Start on Monday

Do not press **Start sprint** today. A sprint started on Sunday spends its burndown on a weekend.

Monday 9:00 → press Start → the clock begins.

---

## Done checklist

- [ ] Project `POR` exists, team-managed Scrum
- [ ] 14 epics created with the `E#` prefix
- [ ] 77 stories imported with points and epic links
- [ ] Board columns and swimlanes configured
- [ ] 5 filters saved
- [ ] Sprint `S01 — Foundation` created with 7 stories, 21 points
- [ ] Sprint starts Monday, not today

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Story points field missing | Estimation not enabled | Project settings → Features → Estimation → Story points |
| Epic link column rejected | Epics do not exist yet | Create epics in Step 2 before importing |
| Import creates duplicates | Ran the full file twice | The test import left two issues; delete them by key |
| Board shows no sprint | No sprint created | Backlog → Create sprint |
| Cards unreadable | Too many fields on the card | Card layout → summary, points, labels, flag only |
| Priority values rejected | Custom priority scheme | Map to default values: Highest, High, Medium, Low, Lowest |

---

## After the session

You have a board, an ordered backlog, and a scoped sprint. **Stop configuring.** Open `../06-roadmap.md`, read the S1 row, and get to work on Monday.
