# 10 — Decision Log

A lightweight ADR (Architecture Decision Record) log. The purpose is not documentation for its own sake; it is to stop yourself from re-litigating the same decision every three weeks.

**When to write an entry:** the decision costs more than a day of work, is hard to reverse, or will be questioned later.

**Status values:** `Proposed` → `Accepted` → `Superseded` / `Rejected`

---

## Template

```md
## ADR-000 — [Short title]

**Date:** YYYY-MM-DD
**Status:** Proposed | Accepted | Superseded by ADR-000 | Rejected

**Context**
What situation forced a decision? Include constraints, not preferences.

**Options considered**
1. Option A — pros / cons
2. Option B — pros / cons
3. Option C — pros / cons

**Decision**
What was chosen, in one sentence.

**Consequences**
What becomes easier. What becomes harder. What is now explicitly out of scope.

**Revisit if**
The condition that would justify reopening this.
```

---

## ADR-001 — Documentation lives in the repository

**Date:** 2026-11-15
**Status:** Accepted

**Context**
The project needs strategy, process, content, and quality standards to stay consistent across weeks. Notes scattered across chat, Notion, and memory decay into contradictions, and contradictions are expensive when a recruiter asks about something on the site.

**Options considered**

1. **Docs in the repo as Markdown** — versioned, greppable, lives next to the code, zero cost.
2. Notion or Confluence — nicer editing, but a second source of truth and another place to fall out of sync.
3. No formal docs — fastest to start, slowest to maintain.

**Decision**
All planning documentation lives in this repository as Markdown. Jira holds execution state only.

**Consequences**

- Easier: history, diffs, grep, and a single place to look.
- Harder: editing prose in an editor instead of a rich text UI.
- Out of scope: a wiki or knowledge base for v1.

**Revisit if**
The documentation exceeds roughly 30 files and navigation becomes the problem rather than the content.

---

## ADR-002 — One-week sprints, solo Scrum

**Date:** 2026-11-15
**Status:** Accepted

**Context**
The project is a solo effort with `[TBD]` hours per week. Long sprints hide estimation errors; short sprints surface them while they are still cheap. Scrum's value here is the timebox and the review, not the ceremonies.

**Options considered**

1. **One-week sprints** — fast feedback, small commitments, higher ceremony overhead relative to work.
2. Two-week sprints — less overhead, more room for a bad week to hide.
3. Kanban with no sprints — flexible, but no forcing function for shipping.

**Decision**
One-week sprints with Monday planning and Friday review, adapted for a single person holding all three accountabilities.

**Consequences**

- Easier: weekly shipping, honest velocity after three sprints.
- Harder: planning overhead is proportionally higher; a lost day hurts more.
- Out of scope: multi-team scaling, story point comparisons with other people.

**Revisit if**
Three consecutive sprints miss the goal by more than 30%, or capacity drops below roughly 8 hours per week.

---

## ADR-003 — Ship v0.5 publicly before the site is good

**Date:** 2026-11-15
**Status:** Accepted

**Context**
Portfolios fail in private. Polishing without feedback optimizes for an imagined reviewer, and the imagined reviewer is always wrong in the same direction: too impressed by craft, too forgiving of confusion.

**Options considered**

1. **Ship at the end of Sprint 2 to three people** — early, uncomfortable, informative.
2. Ship only at launch — safer emotionally, riskier strategically.
3. Ship continuously to the public — maximum feedback, maximum embarrassment risk.

**Decision**
Deploy a real, imperfect version at the end of Sprint 1, and share v0.5 with three trusted people at the end of Sprint 2. Public launch remains Sprint 8.

**Consequences**

- Easier: catching positioning problems before the design is frozen.
- Harder: tolerating a version of your work that you would not show publicly.
- Out of scope: public marketing before v1.0.

**Revisit if**
Feedback on v0.5 consistently misses the point, which would suggest the audience for early feedback is wrong.

---

## ADR-004 — No CMS for v1

**Date:** 2026-11-15
**Status:** Accepted

**Context**
The site has three case studies, one About page, and a landing page. A CMS solves a problem the project does not have: frequent editing by non-technical authors.

**Options considered**

1. **Markdown or typed content in the repo** — zero cost, validated at build, versioned with the code.
2. Headless CMS (Sanity, Contentful) — nice editing, adds a dependency, a schema, and a failure mode.
3. Database-backed content — maximum flexibility, maximum maintenance.

**Decision**
Content lives in the repository, validated at build time. Editing a case study is a commit.

**Consequences**

- Easier: performance, cost, deploy simplicity, content versioning.
- Harder: editing from a phone.
- Out of scope: non-technical contributors for v1.

**Revisit if**
Case study publishing becomes frequent enough that a commit is a real friction, or a collaborator needs to edit content.

---

## ADR-005 — One signature interaction, not five

**Date:** 2026-11-15
**Status:** Accepted

**Context**
"Special" and "busy" are easy to confuse. Every additional signature moment dilutes the memorable one, multiplies the performance risk, and increases the accessibility surface area.

**Options considered**

1. **One interaction, executed perfectly** — memorable, measurable, maintainable.
2. Three or four interactions — more chances to impress, more chances to jank.
3. None, pure typography — defensible, but gives up the "experience" differentiator.

**Decision**
Budget exactly one signature interaction for v1. It must have a reduced-motion equivalent and a measured frame budget. Any second interaction is a post-launch experiment.

**Consequences**

- Easier: focus, performance, accessibility, testing.
- Harder: saying no to ideas that would individually be good.
- Out of scope: 3D scenes, scroll hijacking, custom cursors, and autoplay video as signature moments.

**Revisit if**
The chosen interaction cannot meet the frame budget after a proper spike, in which case the type system carries the "special" claim instead.

---

## ADR-006 — Static-first with progressive enhancement

**Date:** 2026-11-15
**Status:** Proposed

**Context**
The audience includes recruiters on mobile data and peers who will disable JavaScript to see what happens. A static build with selective hydration satisfies both, and removes an entire class of failure.

**Options considered**

1. **Static generation + islands** — fast, resilient, simple hosting.
2. Full SPA — easier app-like interactions, worse first paint and SEO.
3. Server rendering on every request — flexible, unnecessary for three pages.

**Decision**
Static generation by default. JavaScript only where interaction requires it. The site must be readable and navigable with JavaScript disabled.

**Consequences**

- Easier: performance, hosting cost, SEO, resilience.
- Harder: stateful interactive components need explicit boundaries.
- Out of scope: real-time features, personalization.

**Revisit if**
A feature appears that genuinely requires client-side state across routes, which is unlikely for a portfolio.

---

## ADR-007 — Stack: Astro with React islands

**Date:** 2026-11-15
**Status:** Accepted

**Context**
The site has three content routes, one signature interaction, a hard performance budget, and a single builder with strong React and Angular experience. The stack has to ship almost no JavaScript by default while still allowing a rich interactive moment.

**Options considered**

1. **Astro + React islands** — static HTML everywhere, React only inside the island, content validated at build.
2. Next.js App Router — strong ecosystem and familiar to recruiters, but more baseline JS and more framework surface than three pages justify.
3. Vite + React SPA — simplest mental model, worst first paint and SEO without extra prerender work.
4. Angular — deepest personal experience, heaviest runtime for a content site.

**Decision**
Astro with React islands, Tailwind, MDX content collections, and a Zod schema that fails the build when a case study is missing an outcome or a decision. Deploy on Vercel.

**Consequences**

- Easier: performance, SEO, accessibility, content validation, hosting cost.
- Harder: the framework is less familiar to some reviewers, so the colophon explains the choice in one sentence.
- Out of scope: server-rendered dashboards, auth, runtime data fetching.

**Revisit if**
The signature interaction needs cross-route state, or Vercel's free tier stops covering the traffic.

---

## ADR-008 — Stack changed to Next.js (supersedes ADR-007)

**Date:** 2026-11-15
**Status:** Accepted — decision made by the owner

**Context**
ADR-007 chose Astro for the smallest possible JavaScript payload. The owner reviewed the proposal and chose Next.js instead, with server-side rendering available where it earns its place. The reasoning is legitimate: Next.js is the framework he wants on his resume, it keeps React as the primary model, and React Server Components close most of the payload gap for a content site.

**Options considered**

1. Keep Astro — technically leaner, but the owner cannot currently explain it confidently in an interview.
2. **Next.js App Router** — familiar keyword, server components, SSR available, higher baseline JS.
3. Plain HTML — leanest, but no content pipeline and the slowest to author.

**Decision**
Next.js App Router with React Server Components, MDX content, Zod validation in a prebuild script, and Vercel hosting. All content routes are statically generated; SSR is enabled per route only when request data is genuinely required. The contact form uses a Server Action, so server-side code exists where it matters.

**Consequences**

- Easier: interview conversations, React mental model, SSR availability, image and font tooling.
- Harder: roughly 30–40 kB more baseline JavaScript, and a content pipeline that must be written rather than inherited.
- Out of scope: runtime data fetching on content routes, CMS, personalization.

**Revisit if**
The performance budget cannot be met on a real device, in which case the fallback is static export plus a lighter router.

---

## ADR-009 — Language: Spanish for everything the world reads

**Date:** 2026-12-04
**Status:** Accepted — decision made by the owner

**Context**
The owner applies to job offers in Colombia. On 2026-12-04 he stated: *"Remember we work in English, but all we write in the repo and the portfolio web should be in Spanish, because I'm applying to job offers in Colombia."* Until today every document in this repository was written in English.

**Options considered**

1. **English everywhere** — matches the remote-first LATAM/US target recorded in `15-requirements.md`, but reads foreign to a recruiter in Cali and to the market he just named.
2. **Spanish for public content, English for engineering content** — chosen.
3. **Full bilingual from day one** (`next-intl`, `/es` + `/en`) — doubles content work before a single case study exists.

**Decision**
The portfolio website and the repository's public-facing text are written in **Spanish**. Applied on 2026-12-04: `<html lang="es">`, page copy, metadata title, README, code comments. Code identifiers, script names and CI configuration stay in English, because that is the industry convention and the tooling itself is English.

**Consequences**

- Easier: a recruiter in Colombia reads the site without friction, and the copy matches the market he named.
- Harder: the remote-first US target in `15-requirements.md` is now underserved — a Spanish-only site does not survive an English-speaking screen.
- Reversible at moderate cost: the Next.js App Router makes adding an `/en` route later a translation pass over `app/`, not a rebuild.
- Scope still open: whether the 18 internal planning documents also change language, pending the owner's answer.

**Revisit if**
He applies outside Colombia, or approval #2 (the audience) is signed with a target that includes English-speaking employers.

---

## ADR-010 — Language reversed: English everywhere, Spanish README added (supersedes ADR-009)

**Date:** 2026-12-06
**Status:** Accepted — decision made by the owner

**Context**
ADR-009 (2026-12-04) put the site copy, the README and the code comments in Spanish, because the owner said he was applying to job offers in Colombia. Two days later he reversed it: *"I work entirely in English and I regret my decision. I want everything in this project in English, but also I want a Spanish version of the README file."* He also confirmed option A on the open scope question: the 18 internal planning documents stay in English.

**Options considered**

1. Keep ADR-009 — consistent with a Colombia-only reading of the audience, but the owner works in English and the remote-first target in `15-requirements.md` needs English.
2. **English everywhere + one Spanish README** — chosen.
3. Full bilingual (`/es` + `/en` routes) — content cost before a single case study exists.

**Decision**
Everything in this project is written in **English**: site copy, `<html lang>`, the primary README, code comments, identifiers, script names and CI configuration. The single exception is **`../README.es.md`**, a Spanish translation of the README linked from the top of `../README.md` (and linking back), so a recruiter who lands on the repository from Colombia can read it without friction.

**Consequences**

- The remote-first LATAM/US target in `15-requirements.md` is served again, and the site copy matches the language the owner actually works in.
- One recurring cost: `../README.es.md` must be updated whenever `../README.md` changes, or it goes stale. The language link at the top of each file is the reminder.
- ADR-009 is void. It is kept in this log for the record — it cost two days and one extra file.

**Revisit if**
`../README.es.md` falls more than one update behind `../README.md`, or the owner decides Colombia is the only market again.
