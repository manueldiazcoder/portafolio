# Sprint 0 — Discovery

**Dates:** Mon 2026-11-16 → Fri 2026-11-20
**Sprint goal:** All strategy decisions are written down, and the backlog exists in Jira.

---

## Sprint backlog

| ID | Story | Pt | Status |
|---|---|---|---|
| P-001 | Positioning statement resolved | 2 | ☐ |
| P-002 | Target market and role defined | 2 | ☐ |
| P-003 | Benchmark teardown of 8 sites | 3 | ☐ |
| P-004 | Three publishable projects assessed | 3 | ☐ |
| P-005 | Success metrics and measurement plan | 2 | ☐ |
| P-006 | Jira configured, top 20 stories estimated | 3 | ☐ |
| P-007 | Spike: stack, hosting, domain | 3 | ☐ |

**Commitment:** 18 points, with 4 points of buffer. The buffer is for the spike, which will probably take longer than expected. It always does.

---

## Day by day

### Monday — Decide who this is for

**Morning (2 h)**

- [ ] Read `../00-project-charter.md` and `../01-product-vision.md` end to end.
- [ ] Fill every `[TBD]` in charter §1–5 and vision §1–2.
- [ ] Write the one-sentence test from `../01-product-vision.md` §9. Read it aloud. Rewrite it twice.
- [ ] Choose the target: local market, US remote, or global. Write the reason in one line.

**Afternoon (1.5 h)**

- [ ] P-006: Create the Jira project. Use the exact configuration in `../04-jira-setup.md`.
- [ ] Create the 14 epics from `../05-backlog.md`.
- [ ] Import the CSV or paste the top 20 stories manually.

**Definition of done for today:** a stranger could read the positioning statement and correctly guess the role you are applying for.

---

### Tuesday — Look at the market

**Morning (2 h)**

- [ ] P-003: Eight benchmark sites. For each, record what works in the first 10 seconds, what to steal, what to avoid.
- [ ] Screenshot the first viewport of each. Put them in one folder and look at all eight together.
- [ ] Write the paragraph: "What everyone does that I will refuse to do, and what none of them do that I will own."

**Afternoon (2 h)**

- [ ] P-004: Score each project on four axes: publishable, evidence available, outcome known, NDA risk.
- [ ] Pick the three. If you only have two, stop and revise O2 in the charter now.
- [ ] For each chosen project, write the single most impressive honest number you can attach to it.

**Definition of done for today:** you can name the three case studies and the order they will be built.

---

### Wednesday — Make it measurable

**Morning (1.5 h)**

- [ ] P-005: Confirm the four objectives and their key results. Adjust targets if the baseline is unknown, and mark them as hypotheses.
- [ ] Define the funnel events. Write them in `../08-metrics-and-experiments.md`.
- [ ] Decide the analytics tool and confirm its free tier covers your traffic.

**Afternoon (2 h)**

- [ ] P-007: Spike on stack and hosting. Three options, one page each: cost, deploy path, performance ceiling, migration cost.
- [ ] Decide the domain. Buy it, or schedule the purchase for Sprint 1.
- [ ] Write the decision entry in `../10-decision-log.md`.

**Definition of done for today:** the stack decision is written down with a reason, and the domain situation is resolved.

---

### Thursday — Build the backlog

**Morning (2 h)**

- [ ] Import the full backlog into Jira. Verify epic links and story points.
- [ ] Order the top 20 by value. Re-estimate anything that feels wrong.
- [ ] Add the `panel:` label to every story that has an owner from `../02-expert-panel.md`.

**Afternoon (1.5 h)**

- [ ] Set up the board columns, swimlanes by epic, and card layout.
- [ ] Create the saved filters and the `Portfolio — Health` dashboard.
- [ ] Add the six automation rules from `../04-jira-setup.md` §9. Test rule 1 once.

**Definition of done for today:** opening Jira tells you exactly what to do next without opening any other document.

---

### Friday — Review, retro, and freeze the plan

**Morning (2 h)**

- [ ] Fill the remaining `[TBD]` in `../12-design-brief.md` §3 (chosen direction comes in S1, but the constraints should be set now).
- [ ] Confirm the sprint capacity number. If it is below 12 points, cut scope in S1–S2 now, not later.
- [ ] Update `../../README.md` status.

**15:00 — Sprint review (30 min)**

Answer, in writing:

1. Which of the seven stories meets its acceptance criteria? Show the evidence.
2. What did I learn that changes the plan?
3. Which assumption in the charter turned out to be wrong?

**15:30 — Retrospective (20 min)**

| Keep | Drop | Try |
|---|---|---|
| | | |

Pick **one** Try for Sprint 1. Write it as a story with a due date.

**16:00 — Close the sprint in Jira.** Move unfinished work to the top of the backlog or delete it. Do not carry it silently.

---

## Sprint 0 exit checklist

- [ ] No `[TBD]` remains in charter §1–5 or vision §1–2.
- [ ] `../15-requirements.md` signed off by all five experts.
- [ ] Three case studies chosen, with evidence confirmed.
- [ ] Four objectives with measurable key results.
- [ ] Funnel events defined.
- [ ] Stack, hosting, and domain decided, with a decision entry.
- [ ] Jira has 14 epics, 77 stories, and the top 20 estimated.
- [ ] Board, filters, dashboard, and automation working.
- [ ] Sprint 1 goal written and the backlog for it is Ready.

---

## If you fall behind

Drop in this order: P-005 (metrics can be refined in S6), then reduce P-003 to five sites. **Do not drop P-004.** Content availability determines whether the entire roadmap is viable, and discovering a content problem in Sprint 5 costs a month.

---

## Demo script for Friday (60 seconds)

> "I'm building a portfolio for `[role]` roles in `[market]`. The claim is `[one sentence]`. I'll prove it with three case studies: `[name]`, `[name]`, `[name]`. The site has one signature interaction, a strict accessibility and performance floor, and a recruiter path that takes under 90 seconds. The backlog has 221 points, of which 174 are must-have. Sprint 1 ships the foundation: type, color, layout, and a live deploy."

If you cannot say that without notes, the sprint is not done.
