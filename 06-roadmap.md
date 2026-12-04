# 06 — Roadmap

**Strategy:** ship a thin, real version of the site early (end of Sprint 2), then deepen it. A portfolio that exists and is imperfect beats a perfect one in a private repo.

**Cadence:** one-week sprints, 20% buffer in each.
**Capacity assumption:** 20 points per sprint, from 40 hours per week of available time. Calibrate after Sprint 1 and edit the numbers below.

At that velocity, the 174 must-have points fit in 8–9 sprints and the full 221 fit in about 11. Launch in roughly 10 weeks including buffer. If capacity drops below 20 hours in a week, the sprint commitment drops with it — the dates do not bend, the scope does.

---

## Release strategy

| Release | When | What it is | Who sees it |
|---|---|---|---|
| **v0.1** | End of Sprint 1 | Deployed shell with real type, color, and layout. No content. | You |
| **v0.5** | End of Sprint 2 | Landing, work index, one real case study, resume link. Ugly but honest. | 3 trusted people |
| **v0.8** | End of Sprint 5 | Three case studies, signature interaction, quality gates mostly green | 10 people, including one recruiter |
| **v1.0** | End of Sprint 8 | Public. All launch gates pass. | Everyone |
| **v1.1+** | Post-launch | Iteration driven by `08-metrics-and-experiments.md` | Everyone |

The point of v0.5 is to break the habit of building in private. Feedback on a real URL is worth more than a month of polish.

---

## Sprint plan

### S0 — Discovery (current sprint)

**Sprint goal:** All strategy decisions are written down, and the backlog exists in Jira.

| Deliverable | Stories |
|---|---|
| Positioning and audience decided | P-001, P-002 |
| Benchmark teardown complete | P-003 |
| Publishable content assessed | P-004 |
| Metrics defined | P-005 |
| Jira configured, top of backlog estimated | P-006 |
| Stack, hosting, domain recommended | P-007 |

**Exit criteria:** `00-project-charter.md` and `01-product-vision.md` have no `[TBD]` in sections 1–5. Jira has 14 epics and at least 20 estimated stories.

---

### S1 — Foundation

**Sprint goal:** A deployed page exists with the final typography, color, and layout system.

| Deliverable | Stories |
|---|---|
| Visual direction chosen | P-010, P-011 (8 pts) |
| Type and color tokens in code | P-012, P-013 (5 pts) |
| Repo, CI, deploy pipeline | P-050, P-051 (6 pts) |
| Spacing tokens | P-040 (2 pts) |

**Committed: 21 points.** Layout primitives (P-041, P-043) and the global shell (P-053) move to S2 so the sprint fits the 20-point capacity.

**Exit criteria:** `v0.1` is live at a preview URL with the real type and color system. Lighthouse runs in CI. Type and spacing render correctly at 320 px and 1440 px.

---

### S2 — First Slice (vertical, end to end)

**Sprint goal:** A visitor can identify my role, read one real case study, and download my resume, on a phone.

| Deliverable | Stories |
|---|---|
| Hero with role and CTAs | P-020, P-054 |
| Work index | P-055 |
| Case study template + case study one | P-056, P-022 |
| Content pipeline | P-052 |
| Resume link | P-058, P-025 |
| Core components | P-042 |

**Exit criteria:** `v0.5` shared with three people. One of them can explain what you do after 10 seconds, without you prompting.

⚠️ **This is the hardest sprint.** It crosses design, content, and engineering for the first time. Protect the buffer.

---

### S3 — Case Study Depth

**Sprint goal:** A hiring manager reads a case study and can describe my decisions back to me.

| Deliverable | Stories |
|---|---|
| Decision blocks and outcome metrics | P-070, P-071 |
| Case studies two and three drafted | P-023, P-024 |
| About page | P-021 |
| Process artifacts, if time allows | P-072 |

**Exit criteria:** Three case studies published and reviewed twice each. Every claim has a number, an artifact, or a link.

---

### S4 — Signature

**Sprint goal:** One interaction makes the site memorable and still passes the performance budget.

| Deliverable | Stories |
|---|---|
| Spike and prototype | P-060, P-061 |
| Production implementation | P-062 |
| Reduced-motion and no-JS fallback | P-063 |
| Measured evidence | P-064, P-094 |

**Exit criteria:** 60 fps on a mid-range Android. LCP within budget. The interaction is disabled cleanly under `prefers-reduced-motion`.

⚠️ **Timebox the spike to four hours.** If the approach is not clear by then, choose the simplest one that works.

---

### S5 — Recruiter Path and Content Polish

**Sprint goal:** A recruiter reaches my resume in one click and my contact in two.

| Deliverable | Stories |
|---|---|
| Above-fold and sticky CTAs | P-130, P-131 |
| Skim mode content | P-132 |
| Contact form | P-133 |
| Navigation and page outlines | P-030, P-031 |
| 90-second path documented and tested | P-032 |

**Exit criteria:** `v0.8` reviewed by one actual recruiter or hiring manager. Their first three criticisms become backlog items.

---

### S6 — Quality Pass

**Sprint goal:** Accessibility and performance meet the budgets, verified by hand.

| Deliverable | Stories |
|---|---|
| Semantic and keyboard audit | P-080, P-081 |
| Contrast and screen reader testing | P-082, P-083 |
| Motion preference | P-085 |
| Image, font, and bundle budgets | P-091, P-092, P-093 |
| Lighthouse CI thresholds | P-090 |

**Exit criteria:** Zero blocking panel issues. Two real devices tested. No known accessibility debt.

---

### S7 — Launch Prep

**Sprint goal:** Everything is ready for a public launch except the button press.

| Deliverable | Stories |
|---|---|
| Metadata, OG images, sitemap, structured data | P-100, P-101, P-102, P-103 |
| Analytics and funnel events | P-104, P-105 |
| Cross-browser matrix | P-111 |
| Monitoring | P-113 |
| Announcement copy | P-112 |
| Full pre-launch checklist | P-110 |

**Exit criteria:** The checklist in `00-project-charter.md` §7 passes in production, not in preview.

---

### S8 — Launch

**Sprint goal:** The site is public, announced, and instrumented.

| Deliverable | Stories |
|---|---|
| Launch | — |
| Monitoring watch (first 48 h) | P-113 |
| Retro | P-114 |
| First iteration stories created | P-120 |

**Exit criteria:** Uptime green for 72 hours. At least five real visitors have completed the recruiter path.

---

## Sequencing rules

1. **Nothing visual before the content exists.** Design against real copy, not lorem ipsum. That is why P-020 and P-022 land before the design system is finished.
2. **Deploy in Sprint 1, not Sprint 7.** Deployment problems are cheap early and catastrophic late.
3. **Accessibility is not a sprint.** It is checked every sprint; S6 is a verification pass, not the first time it is considered.
4. **One epic in flight.** If a sprint needs two epics, the sprint is too big.
5. **Buffer is real.** If the buffer is consumed by Wednesday, cut scope on Thursday instead of working the weekend.

---

## Replanning triggers

Re-plan the roadmap when any of these happen:

| Trigger | Response |
|---|---|
| Two consecutive sprints miss the goal by > 30% | Reduce capacity by 25% and re-estimate the top 20 stories |
| A case study turns out to be unpublishable (NDA) | Swap in the next project; do not delay the sprint |
| The signature interaction exceeds 13 points | Ship v1 without it; add it as a post-launch release |
| Velocity stabilizes below 12 points | Stretch the roadmap; do not compress the quality gates |
| You lose interest for a week | Take the week. Log it. Restart with a deliberately small sprint. |

---

## What "on track" looks like

By the end of **Sprint 2**, a stranger can look at your site and correctly state your role. If that is not true, the problem is positioning, not design, and it is cheaper to fix now than in Sprint 7.
