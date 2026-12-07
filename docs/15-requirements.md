# 15 — Requirements

Requirements come before stories. The backlog in `05-backlog.md` was written first, which is backwards; this document now becomes the filter that decides which stories are valid, which are missing, and which are over-built.

**Status:** DRAFT v0.9 — drafted from five expert interviews. **Not approved.** See `16-approvals.md`.
**Owner:** `[YOUR NAME]`
**Last updated:** 2026-11-15
**Rule:** a story that traces to no requirement here is a story that does not get built.

---

## 1. Method

Five perspectives were interviewed separately. Each was asked the same three questions:

1. What are you optimizing for when you land on this site?
2. What makes you leave, distrust, or reject it?
3. What would you require before you say yes?

The answers were converted into requirements with a priority and a traceable story. Where two experts disagreed, the conflict is resolved in §4 — and the resolution is a design decision, not a compromise.

---

## 2. The five interviews

### 2.1 The recruiter

**Optimizing for:** speed of triage. Forty tabs, one hiring manager waiting.

| Question | Answer |
|---|---|
| What do you look for first? | Job title, seniority, location, stack keywords, resume link |
| What makes you leave? | Clever headline with no role, resume below the fold, slow load, no contact path |
| What makes you send it forward? | The facts are where you expect them, and the resume is one click away |

**Requirements produced**

| ID | Requirement | Pri | Story |
|---|---|---|---|
| FR-01 | Role, seniority, and location are readable in the first viewport at 390×844 | M | P-054, P-132 |
| FR-02 | Resume download is available in the hero and the footer | M | P-058, P-130 |
| FR-03 | Contact is reachable in two interactions or fewer from any page | M | P-057, P-133 |
| FR-04 | The work index shows role and outcome per project, not just an image | M | P-055 |
| FR-05 | Hero LCP under 2.5 s on throttled 4G | M | P-134 |

### 2.2 The psychologist

**Optimizing for:** the judgment that happens before conscious reading.

| Question | Answer |
|---|---|
| What happens in the first 50 ms? | Aesthetic and trust judgment, before any word is processed |
| What creates trust? | Specificity, consistency, real artifacts, a human voice |
| What creates doubt? | Contradictions, overclaiming, too many choices, visual noise |

**Requirements produced**

| ID | Requirement | Pri | Story |
|---|---|---|---|
| FR-06 | The first viewport contains exactly one primary action | M | P-054 |
| FR-07 | No claim appears without a number, an artifact, or a link | M | P-022, P-071 |
| FR-08 | The section immediately before contact is proof, not a generic "let's talk" | S | P-055, P-071 |
| FR-09 | Visual rhythm is consistent enough that scanning requires no effort | M | P-040, P-041 |
| FR-10 | At most one signature moment on the entire site | M | P-062, ADR-005 |

### 2.3 The UI designer

**Optimizing for:** craft as evidence.

| Question | Answer |
|---|---|
| What signals craft? | Type system, spacing discipline, hierarchy at 320 px, designed states |
| What signals a template? | Five fonts, gradient soup, centered paragraphs, missing hover states |
| What would you require? | One visual idea, executed completely |

**Requirements produced**

| ID | Requirement | Pri | Story |
|---|---|---|---|
| FR-11 | Maximum two type families, with a documented scale | M | P-012, P-041 |
| FR-12 | Spacing comes from a fixed scale; no arbitrary values | M | P-040 |
| FR-13 | Every interactive element has default, hover, focus, active, and disabled states | M | P-042 |
| FR-14 | Hierarchy is verified at 320 px before any breakpoint above it | M | P-041 |
| FR-15 | One visual idea, stated in a sentence, that a screenshot alone would communicate | S | P-010, P-011 |

### 2.4 The UX designer

**Optimizing for:** the absence of friction, not the presence of features.

| Question | Answer |
|---|---|
| Where do people get lost? | Unclear next action, deep navigation, long pages with no map |
| What does effortless mean? | One obvious action per screen, scannable structure, thumb-reachable controls |
| What would you require? | Every page answers "where am I and what can I do next" |

**Requirements produced**

| ID | Requirement | Pri | Story |
|---|---|---|---|
| FR-16 | Navigation has four items or fewer, with a visible active state | M | P-030 |
| FR-17 | Case studies have a table of contents and a stated reading time | M | P-056 |
| FR-18 | Primary actions are thumb-reachable on a 390 px viewport | M | P-131 |
| FR-19 | No page is a dead end; 404 and empty states offer a route back | S | P-033, P-059 |
| FR-20 | The recruiter path is documented and tested end to end | M | P-032 |

### 2.5 The software engineer

**Optimizing for:** evidence that the person can be trusted with production.

| Question | Answer |
|---|---|
| What do you check first? | Load time, console, keyboard access, then the code |
| What makes you doubt? | 3 MB of JS for three pages, broken images, no README |
| What would you require? | Budgets met, decisions explained, and the source available |

**Requirements produced**

| ID | Requirement | Pri | Story |
|---|---|---|---|
| FR-21 | Static HTML for all content routes; JavaScript only inside islands | M | P-062, ADR-006 |
| FR-22 | Content is schema-validated at build; a malformed case study fails the build | M | P-052 |
| FR-23 | CI gate: lint, types, unit, build, e2e, Lighthouse | M | P-050, P-090 |
| FR-24 | A documented rollback path, tested once | M | P-051 |
| FR-25 | A colophon explaining the stack in one paragraph | S | *new* |

---

## 3. Non-functional requirements

These are the ones that decide whether the site is credible, and none of them are negotiable at launch.

### Performance

| ID | Requirement | Target | Verified by |
|---|---|---|---|
| NFR-01 | LCP, throttled 4G, mid-range Android | < 2.0 s | WebPageTest |
| NFR-02 | INP | < 200 ms | Lab + field |
| NFR-03 | CLS | < 0.05 | Lighthouse CI |
| NFR-04 | Total JS | ≤ 90 kB gzip | Bundle report |
| NFR-05 | Above-the-fold transfer | ≤ 500 kB | Network panel |

### Accessibility

| ID | Requirement | Target |
|---|---|---|
| NFR-06 | WCAG 2.2 AA, automated | 0 critical axe issues |
| NFR-07 | Keyboard path, end to end | Complete, visible focus, no traps |
| NFR-08 | Screen reader | One manual pass with NVDA or VoiceOver |
| NFR-09 | Reduced motion | All non-essential motion disabled |
| NFR-10 | Contrast | 4.5:1 body, 3:1 large text and UI |

### Security and privacy

| ID | Requirement | Target |
|---|---|---|
| NFR-11 | Transport | HTTPS only, HSTS enabled |
| NFR-12 | Headers | CSP without `unsafe-inline`, nosniff, referrer policy |
| NFR-13 | Third-party scripts | Analytics only, no cookies |
| NFR-14 | Personal data | Phone number never published; email only |

### Discoverability

| ID | Requirement | Target |
|---|---|---|
| NFR-15 | Metadata | Unique title and description per route |
| NFR-16 | Social preview | OG image per page, validated |
| NFR-17 | Indexing | Sitemap and robots correct in production |
| NFR-18 | Structure | Valid heading order and landmarks |

### Reliability and cost

| ID | Requirement | Target |
|---|---|---|
| NFR-19 | Deploy time | < 5 minutes |
| NFR-20 | Uptime monitoring | External check every 5 minutes |
| NFR-21 | Monthly cost | $0 on free tiers, excluding domain |
| NFR-22 | Build reproducibility | Same output from the same commit |

---

## 4. Conflicts and resolutions

This section is the reason the document exists. Each row is an argument between two experts, resolved once.

| # | Tension | One side says | The other says | Resolution |
|---|---|---|---|---|
| C1 | Hero composition | **UI:** a full-viewport visual statement, image-led | **Recruiter:** role and seniority in the first second | Type-led hero: the headline carries the facts, no hero image above the fold |
| C2 | Depth vs speed | **Hiring manager:** long, detailed case studies | **Recruiter:** I need five facts in ten seconds | Progressive disclosure: cards with outcome → long-form page with TOC |
| C3 | Motion vs performance | **UI:** the site should feel alive | **Engineer:** 90 kB of JS, maximum | One island, 25 kB budget, measured on a real device, with a reduced-motion fallback |
| C4 | Voice vs keywords | **Copywriter:** a distinctive human voice | **Recruiter:** match the words in the job description | Headline carries the keywords; the subhead carries the voice |
| C5 | Novelty vs familiarity | **UI:** nothing about this should look like a template | **UX:** I must not have to learn your navigation | Novel visual language, completely conventional navigation |
| C6 | Density vs calm | **Psychologist:** fewer choices, lower load | **Hiring manager:** I want the evidence | One primary action per screen; evidence lives one level down, never hidden |
| C7 | Speed vs completeness | **Engineer:** ship the smallest thing that works | **Designer:** a portfolio is judged on craft | Ship v0.5 at Sprint 2, polish in place; craft is a gate, not a phase |

**Escalation rule:** if a conflict is not in this table, it goes to the product goal in `00-project-charter.md` §2. The goal wins.

---

## 5. Expert vetoes

Things each expert forbids outright. A violation is a blocking review issue.

| Expert | Vetoes |
|---|---|
| Recruiter | A headline with no role in it; resume below the fold; icon-only skills |
| Psychologist | More than one primary action above the fold; contradictory claims; animations that delay reading |
| UI designer | Arbitrary spacing values; more than two type families; undesigned states |
| UX designer | Menu depth over two levels; scroll hijacking; dead ends |
| Engineer | A dependency without justification; console errors; unmeasured performance claims; unvalidated content |

---

## 6. Backlog delta

Requirements that no existing story satisfies. Add them at the next refinement; the CSV is regenerated then.

| Proposed | Story | Requirement | Pt |
|---|---|---|---|
| P-135 | Colophon page or section explaining the stack and the tradeoffs | FR-25 | 2 |
| P-136 | Availability and time-zone line in the hero ("Open to remote, GMT-5") | FR-01 | 1 |
| P-137 | Reading progress indicator on case studies | FR-17 | 2 |
| P-138 | "What I'd do differently" as a required schema field | FR-07 | 1 |

Total delta: 6 points. These enter the backlog after Sprint 1 planning, not before.

---

## 7. Sign-off

The requirements are accepted when each expert's checklist passes once, in writing, in this file.

- [ ] **Recruiter:** I found the role, the resume, and the contact without scrolling twice.
- [ ] **Psychologist:** one action per screen; no claim without evidence.
- [ ] **UI:** one visual idea; every state designed; hierarchy survives 320 px.
- [ ] **UX:** every page answers where am I and what next; no dead ends.
- [ ] **Engineer:** budgets defined, CI gates defined, content validated, rollback documented.

**Signed:** `[date]`

---

## 8. What this changes

1. **Stories now need a requirement.** At refinement, any story without an FR or NFR reference is either missing a requirement or missing a reason.
2. **The Friday review checks requirements, not taste.** "I like it" becomes "FR-13 says all five states exist; two are missing."
3. **Conflicts are resolved once.** C1 through C7 stop being weekly arguments.
4. **The backlog gets a delta.** Four small stories, added deliberately, not smuggled in mid-sprint.
