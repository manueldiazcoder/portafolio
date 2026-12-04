# 00 — Project Charter

**Status:** Draft v0.1 (Sprint 0)
**Owner:** `[YOUR NAME]`
**Last updated:** 2026-11-15

---

## 1. Problem statement

Most portfolios are galleries: a grid of screenshots and a list of tools. They prove that someone can produce screens, not that they can make decisions, ship under constraints, or move a business metric.

The result is predictable:

- Recruiters spend **6–8 seconds** deciding whether to keep reading.
- Hiring managers cannot tell what the candidate actually owned versus what the team did.
- Peers find nothing to respect: no tradeoffs, no failure analysis, no craft.

**The gap:** a portfolio that is itself a demonstration of judgment, not a description of it.

---

## 2. Product goal

> Build a portfolio that functions as a working proof of skill — where the design, the experience, and the engineering all carry the same argument — and that gets a qualified recruiter from landing page to contact action in under 90 seconds.

---

## 3. Objectives and key results

| Objective | Key result | Target | How measured |
|---|---|---|---|
| **O1. Earn the first 10 seconds** | Visitors reach the primary work section without scrolling past the fold | ≥ 60% | Analytics event `work_section_view` |
| | Bounce rate on the landing page | < 45% | Analytics |
| **O2. Prove depth, not breadth** | Published case studies with a documented decision and a measurable outcome | 3 | Manual count against `11-content-templates.md` |
| | Average time on a case study | > 2:30 | Analytics |
| **O3. Make it effortless to act** | Recruiter path: landing → resume download or contact in one click | ≤ 2 clicks | Manual funnel test |
| | Inbound qualified conversations per month after launch | `[TBD baseline]` | CRM / inbox tagging |
| **O4. The site is the proof** | Lighthouse mobile: Performance / Accessibility / Best Practices / SEO | ≥ 95 / 100 / 100 / 100 | CI + Lighthouse CI |
| | WCAG 2.2 AA audit | 0 blocking issues | Manual + axe |
| | LCP on a throttled 4G mobile profile | < 2.0 s | WebPageTest |

Key results are deliberately few. If a metric cannot change a decision, it does not belong here.

---

## 4. Scope

### In scope for v1

- One-page landing with identity, proof, and contact path.
- Three case studies in the depth format defined in `11-content-templates.md`.
- A design system: type scale, color tokens, spacing, motion tokens, components.
- **One** signature interaction (see `12-design-brief.md` for the budget rule).
- Resume download (PDF) and a contact path with zero friction.
- Analytics, SEO metadata, Open Graph images, sitemap, robots.
- Accessibility and performance budgets enforced before launch.

### Explicitly out of scope for v1

- A blog or writing section. (Revisit after launch; it becomes a maintenance tax.)
- A CMS with a visual editor. Markdown or typed content is enough for three case studies.
- Authentication, comments, or any user account.
- A dark/light theme toggle, unless it can be done in under four hours without degrading either theme.
- Experimental features that cannot be described in one sentence to a non-technical reader.

Anything added to this list requires a decision log entry (`10-decision-log.md`).

---

## 5. Constraints and assumptions

| Type | Constraint | Impact |
|---|---|---|
| Time | 40 hours per week (8 h/day, Mon–Fri, weekends off) | Full-time effort: one-week sprints at 18–22 points |
| Money | `[TBD]` budget for domain, hosting, fonts, tooling | Prefer free tiers and open-source licenses |
| Skill | Solo builder wearing product, design, and engineering hats | Sequence work to avoid context thrash |
| Content | Case study material may be under NDA | Need a redaction strategy or a fictionalized variant |
| Tooling | Jira free tier | Limits users and automation runs; see `04-jira-setup.md` |

⚠️ **ASSUMPTION:** You have at least three projects you can discuss in public. If not, O2 changes to "two deep case studies plus one teardown," and that must be decided in Sprint 0.

⚠️ **ASSUMPTION:** You can commit to one sprint per week without exception. A missed sprint is data, not failure, but three in a row means the sprint length is wrong.

---

## 6. Stakeholders

| Role | Who | What they need from this project |
|---|---|---|
| Owner / decision maker | `[YOUR NAME]` | Clarity on the next action, always |
| Review board | Expert panel (`02-expert-panel.md`) | A concrete increment they can critique every Friday |
| Primary audience | Recruiters and hiring managers | Fast signal: role, seniority, proof, contact |
| Secondary audience | Peers and potential clients | Depth: decisions, tradeoffs, craft |

---

## 7. Launch gates

Nothing goes public until all of these are true. These are binary, not aspirational.

- [ ] Three case studies published and internally reviewed twice.
- [ ] The 10-second test passes with three people who do not know you.
- [ ] Lighthouse mobile meets the O4 thresholds on a real device, not just in devtools.
- [ ] Keyboard-only navigation works end to end, including the case study reader.
- [ ] `prefers-reduced-motion` disables every non-essential animation.
- [ ] Every page has a title, description, canonical URL, and OG image.
- [ ] Analytics fires the funnel events defined in `08-metrics-and-experiments.md`.
- [ ] Resume PDF is current, under 2 MB, and linked from the hero and the footer.
- [ ] No console errors, no broken links, no placeholder text.
- [ ] You would be comfortable sending the URL to the most senior person you know.

---

## 8. Definition of "special" (operationalized)

"Special" is a feeling, so it has to be converted into things that can be built and reviewed:

| The feeling | The mechanism | Where it is specified |
|---|---|---|
| "This person has taste." | A type system with one expressive face and one workhorse face, plus a strict spacing scale | `12-design-brief.md` |
| "This site feels alive." | One signature interaction, executed perfectly, with a reduced-motion fallback | `12-design-brief.md` |
| "This person thinks." | Case studies structured around decisions and tradeoffs, not screenshots | `11-content-templates.md` |
| "This person ships." | Performance, accessibility, and SEO budgets enforced by CI | `07-definition-of-done.md` |
| "I can hire this person." | A recruiter path with no dead ends and a visible contact action | `01-product-vision.md` |

---

## 9. Budget and capacity

| Item | Value | Notes |
|---|---|---|
| Hours per week | 40 (8 h/day, five days) | Capacity drives sprint commitment, not ambition |
| Sprint length | 1 week | Short cycles reduce estimation error for solo work |
| Capacity per sprint | 20 story points | Committed estimate; calibrate after Sprint 1 using actuals |
| Expected launch | ~10 weeks from Sprint 0 | 9 sprints of must-have scope plus buffer |
| Buffer | 20% of every sprint | Reserved for the unexpected, not for extra scope |
| Launch buffer | 1 full sprint | Non-negotiable |

---

## 10. Governance

- **Cadence:** one-week sprints, Monday planning, Friday review and retro.
- **Source of truth:** this repo. Jira mirrors the backlog, it does not replace these documents.
- **Decision threshold:** more than one day of work, or hard to reverse → write a decision entry first.
- **Scope change:** any new item enters the backlog, never the current sprint. Exceptions require a written note in the sprint review.
- **Quality:** the Definition of Done in `07-definition-of-done.md` overrides any deadline pressure.

---

## 11. Open questions

| # | Question | Status |
|---|---|---|
| 1 | Role and seniority | ✅ Full Stack Developer, junior-to-mid (`13-fact-base.md`) |
| 2 | Three publishable projects | ✅ Four candidates identified; NDA check pending on the real estate system |
| 3 | Existing brand | ⬜ Greenfield assumed; confirm in Sprint 0, day 3 |
| 4 | Deployment target and domain | ⬜ Sprint 1 |
| 5 | Weekly capacity | ✅ 40 hours, Monday to Friday |
