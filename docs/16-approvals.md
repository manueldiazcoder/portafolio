# 16 — Approvals

**Status:** 3 of 5 signed — #2 Audience (2026-12-06), #3 Technology, #5 Rhythm. Still waiting on **#1 The message** and **#4 The quality bar**. `15-requirements.md` stays DRAFT until all five are in.
**Rule:** you decide five things. Everything else I decide, and you can veto at any time.

---

## Why this page exists

In Scrum, the **Product Owner** is you. I am your analyst. An analyst produces drafts, and the owner approves them.

I wrote "v1.0" and "decided" in two documents without your approval. That was wrong. The documents are now marked **DRAFT** and **PROPOSED**, and this page is the gate.

You do not need to be a technology expert to approve these. Each one is written in plain language, with what happens if you say no.

---

## Decision 1 — The message

**What it says:** "I take products from messy requirements to a deployed, documented system — Java and Spring Boot on the back end, Angular and React on the front."

**What it means:** the site claims that you finish things. Not that you write code, but that you take an idea, design the database, build it, deploy it, and document it.

**Why I recommend it:** it comes from your own CV. 7 schemas, 60+ migrations, 7 documented endpoints, Docker, deployed. That is not a claim you have to invent.

**If you say no:** we write a different one from your three projects. It costs one hour.

**Your call:** `[ ] approve` `[ ] change` `[ ] reject`

---

## Decision 2 — The audience

**What it says:** full-stack roles at remote-first companies in LATAM and the US, plus local roles in Cali.

**What it means:** the site is written for the person who hires full-stack developers, not for designers and not for clients.

**Why I recommend it:** it matches your LinkedIn, your stack, and your location. One audience means one message.

**If you say no:** we narrow it to Cali only (smaller market, easier competition) or open it to freelance clients (different site, different copy).

**Your call:** `[ ] approve` `[ ] change` `[ ] reject` → **`change`**, answered 2026-12-06.

### Answer received — 2026-12-06 ✅ confirmed by the owner the same day

> *"I want to apply to offers intern, hybrid or remote principaly in Cali or general Colombia, also I want to apply freelance job offers in spanish, and finally the english in this is a plus for me to stand out as a candidate for this offers type."*

**Analyst's draft of the rewritten decision:**

| | |
|---|---|
| **What it says** | Internship, hybrid, or remote full-stack positions — **primarily in Cali and across Colombia** — plus **freelance work in Spanish**. English appears on the site as a **differentiator** that makes you stand out for these roles, not as the target market. |
| **Primary reader** | A Colombian recruiter or hiring manager screening full-stack developers. |
| **Secondary reader** | A Spanish-speaking freelance client. |
| **English's job** | A signal of range and seniority *inside* the Colombian market. |

**What changes once you confirm:**

- `01-product-vision.md` line 11 — *"remote-first product companies in LATAM and the US"* stops being the headline audience.
- This file, line 40 — freelance was defined as *"different site, different copy."* It now shares this site as a secondary section.
- `00-project-charter.md` already lists *"peers and potential clients"* as the secondary audience — **your answer matches the charter, not the old proposal.** No charter change needed.

**Your call:** ✅ **approved** — the owner confirmed all three points on 2026-12-06: *"Yes, that 3 points are the meant … that are the 3 key objectives for my portfolio."*

**Applied to:** `01-product-vision.md` §1 (positioning + competitor definition), `sprints/s0-answers.md` (marked superseded).

---

## Decision 3 — The technology

**What I proposed:** Astro with React pieces, hosted on Vercel.

**Three options in plain words:**

| Option | What it is, really | Fast? | Effort |
|---|---|---|---|
| **Astro** (proposed) | A printed book. The pages are ready before the visitor arrives | Very fast | Medium |
| **Next.js** | A restaurant kitchen. The page is assembled when someone orders it | Fast, but heavier | Medium-high |
| **Plain HTML** | A handwritten letter. Nothing is generated, nothing to learn | Fastest | Highest for you |

**Why Astro:** it gives you a fast site without giving up React, which is your strongest skill. You write React only for the one special animation.

**What you should know:** all three are reversible in the first week. This is not a marriage. Any of them can produce a portfolio that looks the same to a recruiter.

**If you say no:** we use Next.js if you want a more familiar name on the resume, or plain HTML if you want maximum simplicity and maximum control.

**Your call:** ✅ **Next.js** — chosen 2026-11-15. SSR is available per route; content pages stay static because no page needs request data. The contact form uses a Server Action, so the server is already used where it matters. Details in `14-engineering-plan.md` §3.

**About SSR, in one line:** a static page is built once and served to everyone (fastest). An SSR page is built on every request (slower, but can read cookies or user data). Same React code, different moment. We use static for the three content pages, and the server for the form.

---

## Decision 4 — The quality bar

**What it says:** Lighthouse 95+, WCAG AA accessibility, JavaScript under 90 kB, load under 2 seconds on a phone.

**What it means:** three promises. The site is fast on a cheap phone. It works with a keyboard and a screen reader. It does not ship a heavy pile of code.

**Why I recommend it:** your site is the proof, not the description. A slow site contradicts "I ship quality software." Also: recruiters open portfolios on phones, on mobile data.

**If you say no:** building gets faster by maybe two days, and the site becomes a weaker argument. I do not recommend it, but it is your call.

**Your call:** `[ ] approve` `[ ] relax slightly` `[ ] reject`

---

## Decision 5 — The work rhythm

**What it says:** one-week sprints, about 20 points of work each, a review every Friday.

**What it means:** every Friday you have something finished, and you decide what the next week contains.

**Why I recommend it:** short cycles catch mistakes early. A Friday review is also the moment you look at your own site with fresh eyes.

**If you say no:** two-week sprints mean less planning overhead and slower feedback.

**Your call:** ✅ **One-week sprints** — chosen 2026-11-15.

---

## What I am NOT asking you to decide

These are mine, and you can veto any of them at any time without a meeting:

- File names and folder structure.
- Which Jira fields exist.
- The wording of a requirement.
- The order of tasks inside a sprint.
- Any technical detail that does not change cost, speed, or the visitor's experience.

---

## How to answer

One line is enough. For example:

```
1 approve
2 approve
3 Astro
4 approve
5 1 week
```

Or answer in Spanish and I will translate the decision into the documents. The decision matters more than the language.

---

## Sign-off

| # | Decision | Answer | Date |
|---|---|---|---|
| 1 | Message | | |
| 2 | Audience | ✅ Intern/hybrid/remote in Cali + Colombia · freelance in Spanish · English as a differentiator | 2026-12-06 |
| 3 | Technology | ✅ Next.js, SSR available per route | 2026-11-15 |
| 4 | Quality bar | | |
| 5 | Rhythm | ✅ One-week sprints | 2026-11-15 |

**When this table is full, `15-requirements.md` becomes v1.0 and `14-engineering-plan.md` becomes active.**
