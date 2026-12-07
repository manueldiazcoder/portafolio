# 05 — Product Backlog

**Status:** v0.1 — ordered by value, not by sequence
**Last refined:** 2026-11-15
**Total scope:** 221 points across 77 items, grouped into 14 epics
**Must-have scope:** 174 points. The remaining 47 are Should/Could and are therefore negotiable when a sprint goes sideways.

**How to read this:** each row is a story with testable acceptance criteria. `Pt` is the estimate in story points. `Pri` uses MoSCoW: **M**ust / **S**hould / **C**ould. Anything marked **C** is a candidate for the cut list in `06-roadmap.md`.

**Workflow:** this document is the human-readable version. The importable version lives in `../tools/jira-import/backlog.csv`. When they disagree, this file wins — then regenerate the CSV.

---

## E0 — Discovery & Strategy

*Outcome: the decisions that everything else depends on are written down and defended.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-001 | As the owner, I want a resolved positioning statement so that every later decision has a filter | Who/what/how filled with no brackets; readable aloud in one breath; saved in `01-product-vision.md` | 2 | M |
| P-002 | As the owner, I want the target market and role defined so that the copy speaks to one audience | Role, seniority, market, and remote status written; each appears in the hero copy plan | 2 | M |
| P-003 | As the owner, I want a teardown of eight benchmark sites so that I steal patterns instead of copying surfaces | 8 rows complete; one paragraph naming what everyone does that I will refuse | 3 | M |
| P-004 | As the owner, I want three publishable projects assessed so that I know if the content exists | Each project scored for: publishable, evidence available, outcome known; NDA risk noted | 3 | M |
| P-005 | As the owner, I want success metrics and a measurement plan so that "special" is testable | 4 objectives with targets; instrumentable events listed; baseline where available | 2 | M |
| P-006 | As the owner, I want Jira configured so that execution has one home | Project `POR` exists; 14 epics created; top 20 stories estimated; board columns match the workflow | 3 | M |
| P-007 | As a developer, I want a spike on stack, hosting, and domain so that Sprint 1 does not stall | Written recommendation with 3 options, cost, and deployment path; timeboxed to 4 h | 3 | M |

**Epic total: 18 points**

---

## E1 — Brand & Visual Direction

*Outcome: a direction that could not be mistaken for a template.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-010 | As a visitor, I want the site to feel like one coherent idea so that I remember it | 5 brand attributes written; **1 anchor reference** (changed 2026-12-04, was "moodboard of 20 references"); one sentence describing the visual idea | 3 | M |
| P-011 | As the owner, I want two distinct visual directions so that I choose rather than default | Two documented directions with type, color, and layout samples; a written reason for the chosen one | 5 | M |
| P-012 | As a visitor, I want typography that signals craft so that I trust the work | One expressive face + one workhorse face; license verified; fallback stack defined; loading cost measured | 2 | M |
| P-013 | As a visitor with low vision, I want color choices that meet contrast so that I can read everything | All text/background pairs validated at 4.5:1 (3:1 for large text); tokens documented | 3 | M |
| P-014 | As the owner, I want a wordmark so that the identity holds without a stock logo | Wordmark or mark in SVG; works at 24 px and 200 px; single color version | 3 | S |

**Epic total: 16 points**

---

## E2 — Content & Story

*Outcome: copy that is specific, scannable, and backed by evidence.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-020 | As a recruiter, I want a hero line that states role and value so that I know what I am looking at | Contains role + specialization; under 14 words; no adjective without evidence | 3 | M |
| P-021 | As a hiring manager, I want an About section that explains how I work so that I can predict my experience of working with you | 120–180 words; first person; one specific claim per paragraph | 2 | S |
| P-022 | As a hiring manager, I want case study one in the decision-led format so that I can evaluate judgment | Context, constraint, my role, decision, tradeoff, outcome, reflection; at least one number | 5 | M |
| P-023 | As a hiring manager, I want case study two in the same format so that I can compare | Same structure; a different type of problem; at least one number | 5 | M |
| P-024 | As a hiring manager, I want case study three, including a failure, so that I see honesty and learning | Same structure; failure or reversal documented; what changed afterward | 5 | S |
| P-025 | As a recruiter, I want the site copy to match my resume exactly so that nothing looks inflated | Dates, titles, and company names identical across site, resume, LinkedIn | 2 | M |

**Epic total: 22 points**

---

## E3 — Information Architecture

*Outcome: a visitor always knows where they are and what to do next.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-030 | As a visitor, I want a predictable navigation so that I never feel lost | Max 4 top-level items; active state visible; mobile menu keyboard accessible | 2 | M |
| P-031 | As the owner, I want a page-by-page content outline so that design has something real to lay out | Every section has a purpose, a heading, and a word budget | 3 | M |
| P-032 | As a recruiter, I want a 90-second path so that I can evaluate without reading everything | Documented path: hero → proof → resume → contact; each step reachable in ≤ 2 clicks | 2 | M |
| P-033 | As a visitor, I want useful empty and error states so that the site never feels broken | 404 with a route back; case study fallback when content is missing | 2 | C |

**Epic total: 9 points**

---

## E4 — Design System

*Outcome: consistency becomes cheap and intentional.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-040 | As a developer, I want spacing and layout tokens so that nothing is "off by two pixels" | Scale documented; container widths per breakpoint; tokens exported as variables | 2 | M |
| P-041 | As a developer, I want a responsive type scale so that hierarchy survives every viewport | 5 steps minimum; fluid where appropriate; line lengths 45–75 characters | 3 | M |
| P-042 | As a developer, I want core components so that I build once and reuse | Button, link, tag, card; all states: default, hover, focus, active, disabled | 5 | M |
| P-043 | As a developer, I want section primitives so that pages compose predictably | Section shell with spacing variants; container; grid utility | 3 | M |
| P-044 | As a developer, I want motion tokens so that timing feels consistent | 3 durations, 2 easings, documented usage rules | 2 | S |
| P-045 | As the owner, I want component notes so that future-me does not guess | One page per component: purpose, props, states, do/don't | 2 | C |

**Epic total: 17 points**

---

## E5 — Core Build

*Outcome: a deployable site with real content, not a mockup.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-050 | As a developer, I want a repository with linting and CI so that quality is automatic | Lint + typecheck on push; build fails on error; conventional commits | 3 | M |
| P-051 | As a developer, I want preview and production deploys so that I can review on a real device | Every PR gets a preview URL; production deploy on merge; rollback documented | 3 | M |
| P-052 | As the owner, I want a content pipeline so that writing a case study does not require code | Markdown or typed content; required fields validated at build time | 5 | M |
| P-053 | As a visitor, I want a global layout so that every page feels part of one site | Header, footer, skip link; layout shift zero on load | 3 | M |
| P-054 | As a recruiter, I want a hero that answers who/what/how so that I keep reading | Name, role, one-line value, primary CTA, secondary CTA all above the fold on mobile | 3 | M |
| P-055 | As a recruiter, I want a work index so that I can scan three projects in 20 seconds | Three cards with problem, role, outcome; no screenshot-only cards | 3 | M |
| P-056 | As a hiring manager, I want a case study template so that every story reads the same way | Sections in fixed order; table of contents on long pages; reading time shown | 5 | M |
| P-057 | As a recruiter, I want an About and Contact page so that I can reach you | Email as a mailto link; no required form fields beyond name/email/message | 3 | M |
| P-058 | As a recruiter, I want the resume as a PDF so that I can attach it to an application | Under 2 MB; accessible text layer; linked from hero and footer; dated | 2 | M |
| P-059 | As a visitor, I want a 404 that helps me recover so that I do not bounce | Links to home and work; styled consistently; returns proper status code | 1 | C |

**Epic total: 31 points**

---

## E6 — Signature Interaction

*Outcome: one memorable moment that performs and degrades gracefully.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-060 | As a developer, I want a spike comparing three interaction approaches so that I choose on evidence | Three options with performance, effort, and fallback risk; recommendation written | 3 | M |
| P-061 | As a visitor, I want the interaction prototyped so that I can feel the timing before building it | Clickable or scrollable prototype; timing approved; mobile behavior defined | 5 | M |
| P-062 | As a visitor, I want the signature moment in production so that the site is memorable | Implemented; 60 fps on a mid-range Android; no layout shift; tested on Safari iOS | 8 | S |
| P-063 | As a visitor who prefers reduced motion, I want a calm equivalent so that the site is usable | Full experience with animations removed; content order unchanged; no information lost | 3 | M |
| P-064 | As a developer, I want measured evidence so that the claim "it performs" is true | Frame timings recorded on device; LCP and INP within budget; numbers saved to the issue | 2 | M |

**Epic total: 21 points**

---

## E7 — Case Studies (depth)

*Outcome: proof of judgment, not a screenshot gallery.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-070 | As a hiring manager, I want decision blocks so that I can see how you think | Each major decision has: options considered, choice, tradeoff, result | 5 | M |
| P-071 | As a hiring manager, I want outcome metrics presented honestly so that I trust the numbers | Baseline, change, timeframe, and measurement method stated; no orphan percentages | 2 | M |
| P-072 | As a peer, I want process artifacts so that I can judge craft | Sketches, wireframes, code snippets, or diagrams, each with a caption explaining why it exists | 3 | S |
| P-073 | As a hiring manager, I want a reflection section so that I see maturity | "What I would do differently" present in all three case studies | 2 | S |

**Epic total: 12 points**

---

## E8 — Accessibility

*Outcome: WCAG 2.2 AA, verified by hand.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-080 | As a screen reader user, I want correct landmarks and headings so that I can navigate | One `h1` per page; landmarks present; heading order has no skipped levels | 3 | M |
| P-081 | As a keyboard user, I want a complete path so that I can use the site without a mouse | Skip link works; focus visible on every interactive element; no traps | 3 | M |
| P-082 | As a low vision user, I want sufficient contrast so that I can read | Automated audit passes; manual check of text over images and gradients | 2 | M |
| P-083 | As a screen reader user, I want the site tested in reality so that automated tools are not the only gate | Tested with NVDA or VoiceOver; issues logged and fixed | 3 | M |
| P-084 | As a keyboard user, I want forms that announce errors so that I can recover | Labels programmatically linked; errors announced; no color-only signaling | 3 | S |
| P-085 | As a motion-sensitive visitor, I want animation to respect my preference | `prefers-reduced-motion` honored on all animated components | 2 | M |

**Epic total: 16 points**

---

## E9 — Performance

*Outcome: budgets met on hardware that is not yours.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-090 | As a developer, I want performance budgets in CI so that regressions fail the build | Lighthouse CI thresholds: 95 perf, 100 a11y, 100 best practices, 100 SEO | 3 | M |
| P-091 | As a mobile visitor, I want images that load fast so that I do not wait | AVIF/WebP with fallback; correct `srcset`; explicit dimensions; lazy below the fold | 3 | M |
| P-092 | As a mobile visitor, I want fonts that do not flash or shift so that reading is stable | Font subsetting; `font-display` decided; preload only the critical face | 2 | M |
| P-093 | As a mobile visitor, I want minimal JavaScript so that first input is fast | Bundle budget defined; no library over 20 kB without a written justification | 3 | M |
| P-094 | As the owner, I want real-device evidence so that the numbers are not devtools fiction | WebPageTest run on throttled 4G and a physical mid-range phone | 2 | S |

**Epic total: 13 points**

---

## E10 — SEO & Analytics

*Outcome: discoverable and measurable, without surveillance.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-100 | As a search engine, I want accurate metadata so that results are relevant | Unique title/description per route; canonical URLs | 2 | M |
| P-101 | As a recruiter sharing the link, I want a preview card so that it looks professional | OG image per page at 1200×630; validated in two preview tools | 3 | M |
| P-102 | As a search engine, I want a sitemap and robots file so that indexing is clean | Sitemap generated at build; robots points to it; no accidental `noindex` in production | 2 | M |
| P-103 | As a crawler, I want structured data so that the person entity is unambiguous | `Person` schema with `sameAs` links; validated with the Rich Results test | 2 | S |
| P-104 | As the owner, I want funnel events so that I can measure the recruiter path | Events: `resume_download`, `contact_click`, `case_study_view`, `work_section_view` | 3 | M |
| P-105 | As a privacy-conscious visitor, I want to know what is tracked so that I can trust the site | One-paragraph privacy note; no third-party cookies unless justified | 2 | S |

**Epic total: 14 points**

---

## E11 — Launch

*Outcome: public, announced, monitored.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-110 | As the owner, I want the pre-launch checklist completed so that nothing embarrassing ships | All boxes in `00-project-charter.md` §7 checked, in production | 3 | M |
| P-111 | As a visitor, I want the site to work in my browser so that I do not hit a broken page | Tested on Safari iOS, Chrome Android, Firefox, and one desktop Safari | 3 | M |
| P-112 | As the owner, I want announcement copy so that launch is not silent | One LinkedIn post, one X/Twitter post, one short email to 5 people who can amplify | 2 | S |
| P-113 | As the owner, I want monitoring so that I learn about failures before others do | Uptime check; error tracking; a weekly check of the dashboard | 2 | M |
| P-114 | As the owner, I want a launch retro so that the next launch is better | Written retro; three improvements logged as stories | 1 | M |

**Epic total: 11 points**

---

## E12 — Iteration

*Outcome: evidence-based improvement after launch.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-120 | As the owner, I want a 30-day analytics review so that I know what visitors actually do | Funnel report; three hypotheses; decisions recorded | 2 | S |
| P-121 | As the owner, I want five user tests so that I see confusion I cannot see myself | Five sessions, recorded notes, top three friction points ranked | 5 | C |
| P-122 | As the owner, I want an experiment backlog so that improvement is continuous | Ranked experiments with hypothesis and success metric | 2 | C |

**Epic total: 9 points**

---

## E13 — Recruiter Experience

*Outcome: the 90-second path works on a phone, with one hand.*

| ID | Story | Acceptance criteria | Pt | Pri |
|---|---|---|---|---|
| P-130 | As a recruiter, I want a resume CTA above the fold so that I can act immediately | Visible without scrolling at 390×844; 44 px minimum tap target | 2 | M |
| P-131 | As a recruiter on mobile, I want persistent contact access so that I do not hunt | Sticky contact action or footer CTA reachable within one thumb movement | 2 | S |
| P-132 | As a recruiter in a hurry, I want a skim mode so that I can extract facts fast | Role, seniority, stack, location, availability visible in one viewport | 3 | M |
| P-133 | As a recruiter, I want a form that takes 30 seconds so that I actually send a message | Two fields plus message; visible email alternative; success state confirmed | 3 | S |
| P-134 | As a recruiter, I want the site to load quickly on mobile data so that I do not abandon it | LCP < 2.0 s on throttled 4G; total transfer < 500 kB above the fold | 2 | M |

**Epic total: 12 points**

---

## Cut list (if a sprint goes sideways)

Cut in this order. The first four do not reduce the core promise.

1. P-045 Component notes
2. P-033 Empty and error states
3. P-059 Custom 404
4. P-121 User tests (defer to post-launch)
5. P-072 Process artifacts (keep captions, drop the gallery)
6. P-014 Wordmark (use type-only)
7. P-062 Signature interaction (last resort — it is a differentiator, but a broken one is worse than none)

**Never cut:** E8 Accessibility, E9 Performance, P-025 Resume consistency, P-110 Launch checklist.

---

## Ordering principle

The backlog is ordered by **value × confidence ÷ effort**, with one override: anything that de-risks the launch goes first. That is why discovery, deploy pipeline, and content pipeline sit above the parts people will actually admire. Admiration is the goal; shipping is the prerequisite.
