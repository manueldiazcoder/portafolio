# Jira Board Verification — 2026-11-15

First automated read of the board through the Atlassian MCP, and the two defects it found.

**Site:** `manuelcoder.atlassian.net` · **Project key:** `POR` (Jira derived it from the name "portfolio") · **Read/write access confirmed**

---

## What was verified

| Check | Expected | Found | Result |
|---|---|---|---|
| Total issues | 91 | 91 (POR-1 → POR-91) | ✅ |
| Epics | 14 | 14 | ✅ |
| Work items | 77 | 75 `Tarea` + 2 `Historia` | ✅ |
| Story points | 221 | 221, zero items without a value | ✅ |
| Descriptions + acceptance criteria | 77 | 77 | ✅ |
| Priorities and labels | present | present | ✅ |
| Epic links | 77 | **0** | ❌ found |
| Status | To Do | **91 in `Listo`** | ❌ found |

---

## Finding 1 — the project key is `POR`, not `PORT`

Jira generated the key from the project name. Every document that said `PORT` was corrected in the same session:

`../../README.md` · `../04-jira-setup.md` · `../05-backlog.md` · `../14-engineering-plan.md` · `jira-session.md` · `jira-import/verify-board.py`

Rule going forward: **the key in the docs is `POR`**, branch names are `POR-42-short-slug`, and all JQL uses `project = POR`.

---

## Finding 2 — the two "stories" are the two spikes

| Issue | Type on the board | Why |
|---|---|---|
| POR-21 `Spike: stack, hosting, and domain` | `Historia` | The type `Spike` does not exist in a default team-managed project, so the importer mapped it to the nearest available type. |
| POR-53 `Spike three interaction approaches` | `Historia` | Same |

Summary, epic, description, priority, labels, and points survived. No data was lost. A spike is time-boxed research, so leaving it as a work item is correct.

---

## Finding 3 — no epic links (defect, fixed)

**Evidence:** `project = POR AND parent = POR-1` returned **0 issues**. Field `customfield_10014` (the legacy Epic Link) was empty.

**Cause:** in a team-managed project, Jira links a work item to an epic through the **Parent** field, not through a custom "Epic Link" column. The CSV column was accepted at import but stored nothing.

**Fix applied:** 77 write calls, one per work item, setting `parent` to the correct epic.

**Verification after the fix:**

| Epic | Parent | Items |
|---|---|---|
| POR-1 | E0 Discovery & Strategy | 7 |
| POR-2 | E1 Brand & Visual Direction | 5 |
| POR-3 | E2 Content & Story | 6 |
| POR-4 | E3 Information Architecture | 4 |
| POR-5 | E4 Design System | 6 |
| POR-6 | E5 Core Build | 10 |
| POR-7 | E6 Signature Interaction | 5 |
| POR-8 | E7 Case Studies | 4 |
| POR-9 | E8 Accessibility | 6 |
| POR-10 | E9 Performance | 5 |
| POR-11 | E10 SEO & Analytics | 6 |
| POR-12 | E11 Launch | 5 |
| POR-13 | E12 Iteration | 3 |
| POR-14 | E13 Recruiter Experience | 5 |
| | **Total** | **77 / 77** |

**Method note:** the mapping was rebuilt from `../../tools/jira-import/board-import.csv` (summary → epic), matched against the summaries actually on the board, and the run aborted unless all 77 summaries resolved and no duplicates existed. Zero failures.

---

## Finding 4 — every issue was marked Done (defect, fixed)

**Evidence:** 91 issues in `Listo`, 0 in `Por hacer`.

**Cause:** the CSV had no status column, and the importer filled the workflow's last status.

**Fix applied:** 91 transitions to `Por hacer` (transition id `11`), issued in batches of six.

**Verification:** `project = POR AND status = "Por hacer"` → **91**; `status != "Por hacer"` → **0**.

> Note on timing: the first count read returned 84 immediately after the writes. Jira's search index lags by a few seconds; re-reading returned 91. Always re-read before trusting a count taken right after a bulk change.

---

## What a board looks like when it is correct

```
POR  ·  91 issues  ·  221 points
  14 epics, each with its own children
  all work items in To Do
  zero orphans, zero missing estimates
```

## Next — status after Sprint 1 creation (2026-11-15)

| Step | State |
|---|---|
| Step 4 — board settings | ⬜ pending, Jira UI only (columns, group by, view settings) |
| Step 5 — the five filters | ⬜ pending, JQL now written with `project = POR` |
| Step 6 — create sprint | ✅ done by MCP |

### Sprint created

| Field | Value |
|---|---|
| Sprint id | 3 |
| Name | `S01 — Foundation` |
| Goal | A page exists with the final typography, color, and layout system. |
| Start | Mon 2026-11-16 09:00 (GMT-5) |
| End | ~~Fri 2026-11-20 18:00~~ → **Fri 2026-12-11 18:00 (GMT-5)**, extended 2026-12-04 |
| State | **active** since 2026-11-16; original end passed with 0 of 7 done |
| Issues | POR-22 (3) · POR-23 (5) · POR-24 (2) · POR-25 (3) · POR-37 (2) · POR-43 (3) · POR-44 (3) |
| Total | **7 issues, 21 points** |

**Leftover:** Jira also created an empty default sprint, `POR Sprint 1` (id 2, state future). It has no issues. Close it from the Backlog if you want the backlog to show one sprint only.

**Expectation:** with the sprints feature enabled, the board stays empty until a sprint starts. Today you will see the 7 issues in **Backlog → S01 — Foundation**, not on the board. Monday, press **Start sprint** — that is when the board and the burndown begin.
