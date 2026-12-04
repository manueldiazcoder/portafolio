# 09 — Risk Register

Reviewed every Friday during the sprint review. A risk without a trigger is a worry; a risk with a trigger is a plan.

**Scale:** Probability 1–5, Impact 1–5, Score = P × I. Anything ≥ 12 gets a mitigation that is already scheduled, not "we'll see."

---

## Register

| # | Risk | P | I | Score | Mitigation | Trigger |
|---|---|---|---|---|---|---|
| R1 | **Scope creep from "wow" features** | 5 | 4 | 20 | One signature interaction budget; anything else enters the backlog; cut list exists | Two new "wouldn't it be cool if" ideas in one sprint |
| R2 | **No publishable content** (NDA, weak evidence) | 3 | 5 | 15 | Content audit in S0; fallback: fictionalized case study with a clear note, or a public teardown | Fewer than 2 projects pass P-004 |
| R3 | **Design paralysis** (endless exploration) | 4 | 3 | 12 | Two directions maximum, one week, decision logged | No direction chosen by S1 Wednesday |
| R4 | **Over-engineering the build** | 4 | 3 | 12 | Static-first; no CMS, no auth; bundle budget in CI | A dependency added for something CSS could do |
| R5 | **Accessibility treated as a phase** | 3 | 5 | 15 | A11y in the story DoD; keyboard check every sprint | First keyboard test happens after S5 |
| R6 | **Performance regression from motion** | 3 | 4 | 12 | Frame budget measured in S4; CI thresholds | LCP above 2.0 s on throttled 4G |
| R7 | **Burnout / inconsistent weeks** | 3 | 4 | 12 | 20% buffer; one weekly rest day; sprint length is a dial, not a vow | Two weeks with < 50% capacity |
| R8 | **Jira becomes overhead** | 3 | 2 | 6 | Five-minute daily routine; no custom fields without a use | More than 15 min/day maintaining tickets |
| R9 | **Copy sounds generic** | 4 | 3 | 12 | Copywriter checklist; read aloud; one specific claim per paragraph | A sentence could appear on any portfolio |
| R10 | **Recruiter path broken on mobile** | 3 | 5 | 15 | One real phone test per sprint; 44 px targets; sticky CTA | Resume requires more than one tap |
| R11 | **Inconsistent facts across resume, site, LinkedIn** | 3 | 4 | 12 | Single source of truth for dates; P-025 as a blocking gate | Any mismatch found in review |
| R12 | **Launch slips indefinitely** | 3 | 4 | 12 | Fixed launch date in S8; cut list ready; v0.5 shipped early | S6 ends with > 3 blocking issues |
| R13 | **Feedback discourages rather than improves** | 3 | 2 | 6 | Ask specific questions ("what did you think I do?"), not "what do you think?" | You stop showing the site to people |
| R14 | **Cost creep** (fonts, hosting, tools) | 2 | 2 | 4 | Free tiers and open-source licenses; budget written in the charter | Any recurring cost above `[TBD]`/month |

---

## The three that actually matter

### R1 — Scope creep

This is the risk that kills portfolios. The mechanism is always the same: a new idea feels like ambition, so it bypasses the backlog and lands in the current sprint. Two weeks later the site is 60% done in five directions.

**Countermeasure:** the signature budget is one. Not two. One. Everything else is a backlog item with a priority, and priorities are ordered, not negotiated.

### R2 — No publishable content

Design can be invented. Evidence cannot. If you do not have three defensible projects, the whole roadmap changes shape, and it is much cheaper to discover that in Sprint 0 than in Sprint 5.

**Countermeasure:** P-004 is a blocking story in the current sprint. Score each project: publishable, evidence available, outcome known, NDA risk. If the answer is two projects, change O2 in the charter before writing a single line of copy.

### R5 — Accessibility as an afterthought

Accessibility debt is the only debt that cannot be paid down cheaply. Retrofitting focus management and semantics into a finished design system costs more than building it correctly the first time.

**Countermeasure:** it lives in the story DoD. Not in a sprint. Not in a phase. In the definition of done, every time.

---

## Review protocol

At the end of every sprint review:

1. Read the register aloud. (2 minutes)
2. For each risk, ask: **did the trigger happen?** Not "do I feel worried about it."
3. If a trigger fired, the mitigation becomes a story in the next sprint, at the top.
4. If a new risk appeared, add it with a score and a trigger.
5. Retire risks that are no longer possible. A register with 40 items is a register nobody reads.

---

## Escalation rule

If two risks with score ≥ 15 are active at the same time, the sprint goal is cancelled and the sprint becomes a risk-reduction sprint. That is a legitimate sprint, not a failure.
