# S01 — Foundation · Roadmap (rebuilt 2026-12-04)

**Sprint goal:** A page exists with the final typography, color, and layout system.

> **Amended 2026-12-06 by the Product Owner.** The goal originally read *"A **deployed** page exists…"* POR-44 (preview and production deploys, 3 pts) was postponed to Sprint 2 — there is nothing worth showing live yet, and a production deploy would spend 3 points on an empty shell. The word *deployed* left with it.
>
> **What this costs:** the deploy pipeline is now unproven. It is Sprint 2's first story, so the next sprint opens with the launch.
> **What stays:** typography (POR-24), color (POR-25) and layout (POR-37) are untouched, and POR-23 still sets the direction they follow.

**Window:** Mon 2026-11-16 → **Fri 2026-12-11, 18:00 (GMT-5)**. The original end date (Nov 20) passed with 0 of 7 stories done; the end date was extended on 2026-12-04.

**Load:** 7 stories · 21 points · 6 working days left (Dec 4, 7, 8, 9, 10, 11) ≈ **3.5 points/day** against a 4 points/day capacity.

---

## Why this order

Two rules decide the sequence:

1. **Deploy on day two** (`../14-engineering-plan.md` §14) — the pipeline and a real URL exist before any design work, so nothing gets blocked later.
2. **Design is a chain** — attributes → directions → type → color → spacing. Each step consumes the output of the previous one.

So the mechanical work (no dependencies) goes first, then the chain.

---

## Day by day

| Day | Story | Pts | Done when |
|---|---|---|---|
| **Fri Dec 4** — today | **POR-22** Define brand attributes and references | 3 | 5 attributes ✅ · 20 references ✅ · one-sentence visual idea ✅ |
| **Mon Dec 7** | **POR-43** Set up repository with lint and CI | 3 | Lint and typecheck run on push; build fails on error |
| **Tue Dec 8** | **POR-44** Configure preview and production deploys | 3 | Preview per PR; production on merge; rollback documented → **a real URL** |
| **Wed Dec 9** | **POR-23** Produce two visual directions | 5 | Two documented directions; written reason for the chosen one |
| **Thu Dec 10** | **POR-24** typography (2) + **POR-25** color tokens (3) | 5 | License verified, fallback stack defined, load cost measured · every pair ≥ 4.5:1 body, 3:1 large |
| **Fri Dec 11** | **POR-37** spacing and layout tokens + **review & retro** | 2 | Scale documented; container widths per breakpoint; exported as variables |

**Total: 21 / 21.** Friday 16:00–18:00 is review, retro, and closing the sprint.

---

## WIP rule

**One story in `En curso` at a time.** POR-37 was moved back to `Por hacer` on 2026-12-04 to enforce this — it returns on Friday.

---

## Risks

| Risk | Trigger | Response |
|---|---|---|
| POR-23 (5 pts) runs past Wednesday | No decision by Thu 12:00 | Timebox: pick the direction with more evidence, write the reason, move on |
| Approvals #1, #2, #4 still unsigned | Thursday refinement | They do **not** block this sprint — they block Sprint 2 content |
| Nothing ships again | No commit by Mon 18:00 | Escalate: cut POR-23 to one direction, keep the deploy |
| Friday ends with the sprint open | 18:00 Dec 11 with stories unfinished | Close it anyway and carry the remainder into S02 — never silently extend twice |

---

## Definition of done for the sprint

- [ ] 7 of 7 stories in `Listo`
- [ ] A production URL renders with the final type, color, and spacing
- [ ] Review + retro held; one process improvement written down
- [ ] Sprint closed in Jira (closing is one-way — do it on purpose)
