# 08 — Metrics and Experiments

The goal is not traffic. The goal is **qualified conversations**. A portfolio with 40,000 anonymous visitors and zero interviews is a hobby.

---

## North star metric

> **Qualified inbound conversations per month** — emails, LinkedIn messages, or interview invitations that reference the portfolio.

Everything else is a leading indicator for this.

---

## The funnel

```
Impressions (LinkedIn, search, referrals)
        ↓
Landing page view
        ↓
Work section reached        ← the first real signal
        ↓
Case study opened
        ↓
Resume download  or  Contact click
        ↓
Reply / conversation
```

Each step has one event and one question:

| Step | Event | Question it answers |
|---|---|---|
| Landing | `page_view` | Are people arriving, and from where? |
| Proof | `work_section_view` | Does the hero earn the scroll? |
| Depth | `case_study_view` | Is the work interesting enough to open? |
| Intent | `resume_download`, `contact_click` | Is the path frictionless? |
| Outcome | Manual tagging in inbox | Did it produce a conversation? |

---

## Targets for the first 90 days

| Metric | Target | Why this number |
|---|---|---|
| Work section reach rate | ≥ 60% of landing views | Below 40% means the hero is not doing its job |
| Case study open rate | ≥ 35% of work-section views | Below 20% means the index is unclear |
| Resume download rate | ≥ 12% of landing views | The recruiter path is the primary conversion |
| Contact click rate | ≥ 5% of landing views | Higher intent than download |
| Median time on case study | > 2:30 | Depth, not skimming |
| Qualified conversations | `[TBD]`, measured monthly | The only number that changes your life |

These are starting hypotheses, not benchmarks. Adjust after 30 days of real data, and write down why.

---

## Instrumentation plan

| Requirement | Decision |
|---|---|
| Tool | Privacy-friendly analytics (Plausible, Umami, or self-hosted alternative) |
| Cookies | None. No consent banner needed if no personal data is collected |
| Events | Custom events, named in `snake_case`, documented in this file |
| UTM convention | `?utm_source=linkedin&utm_medium=social&utm_campaign=launch_v1` |
| Retention | Whatever the tool's default is; do not build a data warehouse for a portfolio |
| Debug | Verify every event in the tool's debug view before launch |

**Rule:** if an event does not correspond to a decision you would make, do not instrument it.

---

## Experiment template

Copy this into the backlog for every test.

```md
### Experiment: [short name]

**Hypothesis:** If I change [X], then [metric] will [increase/decrease] by [amount],
because [reason grounded in an observation].

**Change:** [what exactly changes]

**Primary metric:** [one metric]

**Guardrail metric:** [something that must not get worse]

**Duration:** [days or visitors, whichever comes first]

**Decision rule:** Ship if [threshold]. Revert if [threshold]. Otherwise, iterate once.

**Result:** [fill after]
```

One experiment at a time. A portfolio does not have the traffic for multivariate testing, and pretending otherwise produces noise with a confidence interval.

---

## First five experiments (post-launch)

| # | Hypothesis | Metric | Effort |
|---|---|---|---|
| 1 | A role-specific headline converts better than a poetic one | `work_section_view` rate | 1 h |
| 2 | Moving the resume link into the hero increases downloads | `resume_download` rate | 1 h |
| 3 | Showing outcome metrics on the work cards increases case study opens | `case_study_view` rate | 2 h |
| 4 | A 60-second "recruiter mode" summary increases contact clicks | `contact_click` rate | 4 h |
| 5 | Shorter case studies (under 6 minutes) hold attention better | median time, scroll depth | 3 h |

Each one is cheap, reversible, and answers a question you actually have.

---

## Reporting rhythm

| Cadence | What to review | Time |
|---|---|---|
| Weekly (Friday) | Funnel snapshot, anything broken, one observation | 10 min |
| Monthly | Targets vs actuals, experiment results, backlog reprioritization | 45 min |
| Quarterly | Is the portfolio still aimed at the right role and market? | 90 min |

The weekly review is ten minutes. If it takes longer, the dashboard has too many numbers on it.

---

## What not to measure

- Page views without a source. A number with no context cannot change a decision.
- Time on page as a proxy for quality. A confused visitor also stays a long time.
- Social likes. They correlate with the platform's algorithm, not with your hiring outcomes.
- "Engagement" as a single blended score. It hides the one step that is actually broken.

---

## Privacy and ethics

- No fingerprinting, no cross-site tracking, no session recording of form fields.
- If you add a newsletter, it gets its own consent and its own page.
- The privacy note is one paragraph in plain language, linked from the footer.
- Analytics should be boring. Boring is trustworthy.
