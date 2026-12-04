# 03 — Scrum Playbook (Solo Edition)

Scrum is a framework for delivering value in small increments while inspecting and adapting. It was designed for teams, but the mechanics work for one person **if you are honest about the parts you are tempted to skip**: the review, the definition of done, and the willingness to cut scope.

This playbook defines how the framework runs on this project. Jira configuration is in `04-jira-setup.md`.

---

## 1. Why Scrum here

| Problem with portfolio projects | What Scrum forces |
|---|---|
| Endless polish with no shipping | A one-week timebox and a demo every Friday |
| Backlog as a wish list | An ordered backlog with a single product goal |
| Unclear progress | A visible increment, not a feeling of progress |
| Scope creep from shiny ideas | New work enters the backlog, never the sprint |
| No learning loop | A retro that produces one process change |

Scrum will not make the design better. It will make you finish it.

---

## 2. Roles: one person, three hats

You hold all three accountabilities. That is allowed for a solo product; what is not allowed is pretending the hats do not exist.

| Accountability | What it means here | The question it forces |
|---|---|---|
| **Product Owner** | Owns the product goal, the backlog order, and the definition of value | "Is this the most valuable thing I could do next?" |
| **Scrum Master** | Owns the process, the timeboxes, and the removal of blockers | "Why did this sprint go sideways?" |
| **Developer** | Owns the increment and the quality gates | "Is this actually done, or does it just look done?" |

**Practical technique:** schedule the hats. Planning on Monday is the Product Owner's hour. The retro on Friday is the Scrum Master's half hour. Everything in between is the Developer's. Do not let the Product Owner interrupt the Developer mid-sprint with a new idea; write it in the backlog and keep going.

The expert panel (`02-expert-panel.md`) plays the role of stakeholders at the review. It is not a real team, but it is a real set of criteria.

---

## 3. Artifacts

| Artifact | Contents | Commitment |
|---|---|---|
| **Product Goal** | The single long-term target for the portfolio | Lives at the top of the backlog; changes rarely |
| **Product Backlog** | Ordered list of everything that might be built | Order is value, not effort |
| **Sprint Backlog** | The subset selected for this sprint, plus the plan | Owned by the Developer hat |
| **Increment** | Something demonstrable at the end of the sprint | Must satisfy the Definition of Done |

**Product Goal for this project:**

> Ship a portfolio that proves design, experience, and engineering judgment, and that a recruiter can navigate in under 90 seconds.

**Sprint Goal format:** one sentence, outcome-shaped, no task lists.

- Bad: "Finish the hero and the nav."
- Good: "A visitor can identify my role and reach my resume in one click, on mobile and desktop."

---

## 4. Events

One-week sprints. Every event has a timebox that you keep even when the work is not finished. The timebox is the mechanism.

| Event | When | Timebox | Output |
|---|---|---|---|
| **Sprint Planning** | Monday, 9:00 | 60–90 min | Sprint goal + selected stories + task breakdown |
| **Daily Scrum** | Every working day, 9:00 | 5–10 min | Three lines in a note or Jira comment |
| **Refinement** | Wednesday, 14:00 | 45 min | Next sprint's stories meet the Definition of Ready |
| **Sprint Review** | Friday, 16:00 | 30–45 min | Increment demo + expert panel checklist |
| **Retrospective** | Friday, right after | 30 min | One improvement, with an owner and a due date |

### Sprint Planning (60–90 min)

1. Restate the product goal and last sprint's outcome. (5 min)
2. Choose the sprint goal in one sentence. (10 min)
3. Select stories from the top of the backlog that serve that goal and fit capacity. (20 min)
4. Break each story into tasks of four hours or less. (20 min)
5. Check the Definition of Ready on every selected story. (10 min)
6. Commit, with a 20% buffer. (5 min)

### Daily Scrum (5–10 min)

Three lines, written not spoken:

- **Moved:** what reached "In Review" or "Done" since yesterday.
- **Blocked:** what cannot progress, and what would unblock it.
- **Next:** the single next action.

If a blocker is older than 24 hours, it becomes a story or a decision entry. Blockers that live only in your head are not tracked, and therefore not removed.

### Refinement (45 min)

The purpose is to make the next sprint boring. A story is Ready when:

- [ ] It has a clear "so that" (value), not just a task.
- [ ] Acceptance criteria are written and testable.
- [ ] It is estimated.
- [ ] Dependencies are identified.
- [ ] It fits in one sprint (if not, split it).
- [ ] The design or content it needs either exists or has its own story.

**Rule:** do not refine more than two sprints ahead. Detail on distant work is waste.

### Sprint Review (30–45 min)

1. Open the increment on a real device. No slides.
2. Walk through each selected story and show it working.
3. Run two panelist checklists in depth, rotating through all eight across sprints.
4. List what did not get done and why, without excuses.
5. Update the backlog based on what you learned.

### Retrospective (30 min)

Three columns, ten minutes of writing:

| Keep | Drop | Try |
|---|---|---|
| What actually worked | What wasted time | One experiment for next sprint |

Then pick **one** Try. One. A retro with five action items produces zero changes.

---

## 5. Estimation

### Story points

Use a modified Fibonacci scale: **1, 2, 3, 5, 8, 13**. Anything larger than 8 gets split.

| Points | Meaning | Rough shape |
|---|---|---|
| 1 | Trivial, no unknowns | Copy tweak, alt text, config change |
| 2 | Small, well understood | A simple component with states |
| 3 | Normal story, some design decisions | A full section with responsive behavior |
| 5 | Half a day to a day, a few unknowns | Case study page template |
| 8 | Large but decomposable | Signature interaction, first version |
| 13 | Too big | Split it |

### Reference stories

Estimate relative to anchors, not in hours. Pick two stories in Sprint 1 and freeze them as the reference: one 3 and one 5. Every later estimate is "bigger or smaller than the reference."

### Solo planning poker

You cannot argue with yourself productively, so argue with a written alternative:

1. Write your first estimate.
2. Write the **opposite** estimate and one sentence defending it.
3. Pick the higher one if the uncertainty is real. Humans systematically underestimate integration work.

### Spikes

When a story has more than one unknown that could change the approach, create a **Spike**: timeboxed to 4 hours, output is a written recommendation, not code. The spike becomes a decision log entry.

### Velocity

- Sprints 1–3 are calibration. Ignore velocity as a planning tool until you have three data points.
- Forecast with a **range**, never a single number: "this sprint is 13–18 points, I am committing to 13."
- Track **completed** points only. Partially done stories score zero, because the increment is the unit of value.

---

## 6. Work in progress

| Column | WIP limit |
|---|---|
| In Progress | 2 stories maximum |
| In Review | 2 stories maximum |
| Epics in flight | 1 |

If a story is stuck, the correct move is to finish or split it, not to start a third one. Context switching is the most expensive thing a solo builder does.

---

## 7. Metrics that matter (and the ones that do not)

| Metric | Why | Where |
|---|---|---|
| Sprint goal met: yes/no | The only commitment that counts | Sprint review |
| Velocity, rolling 3-sprint average | Forecast capacity | Jira velocity report |
| Cycle time per story | Finds bottlenecks in your process | Jira control chart |
| Escaped defects (bugs found after "Done") | Measures whether the DoD is real | Bug label `escaped` |
| Panel blocking issues per sprint | Measures quality trend | Review notes |

Vanity metrics to ignore: total stories created, hours logged, number of commits.

---

## 8. Anti-patterns to watch for

| Anti-pattern | Symptom | Fix |
|---|---|---|
| Sprint theater | You move cards on Friday to make the board look good | Ask "would a stranger call this done?" |
| Backlog as a graveyard | 200 items, none refined | Delete anything not touched in 60 days |
| Definition of Done theater | "Done" means "code exists" | Enforce `07-definition-of-done.md` literally |
| Heroic sprint | 30 points committed, 9 delivered | Cut commitment by 40% next sprint |
| Retro with no change | Same three complaints every week | One Try, with a due date |
| Jira as a second job | 20 minutes a day maintaining fields | Fields serve decisions only |

---

## 9. Weekly rhythm

```
MON  09:00  Sprint Planning (90 min)
MON  10:30  Deep work block
TUE  09:00  Daily (5 min) → Deep work
WED  09:00  Daily → Deep work
WED  14:00  Refinement (45 min)
THU  09:00  Daily → Deep work
FRI  09:00  Daily
FRI  15:00  Buffer / finish line
FRI  16:00  Sprint Review (45 min)
FRI  16:45  Retrospective (30 min)
FRI  17:15  Update docs, log decisions, close sprint in Jira
```

The Friday close is the most important 90 minutes of the week. Skipping it turns Scrum into a to-do list with extra steps.
