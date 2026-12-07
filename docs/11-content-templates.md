# 11 — Content Templates

Content is the part most portfolios get wrong, and it is the cheapest part to fix. A great case study on a plain page beats a beautiful page with three paragraphs of nothing.

---

## Case study template

Target length: **900–1,400 words**. Reading time should be stated at the top.

### Structure

| Section | Words | Purpose | Failure mode |
|---|---|---|---|
| **Title + one-line summary** | 15–25 | What this is and why it mattered | Clever title with no information |
| **At a glance** | 40 | Role, team, timeline, outcome metric | Missing your specific role |
| **Context** | 120–180 | The situation before you arrived | Starting with the solution |
| **Problem** | 150–200 | The specific problem and why it was hard | Generic "users were frustrated" |
| **Constraints** | 100–150 | Time, budget, tech, politics, dependencies | Pretending there were none |
| **My role** | 80–120 | What you owned, what you did not | "We" with no boundary |
| **Decisions** | 300–450 | 2–4 decisions: options, choice, tradeoff, result | Listing tasks instead of choices |
| **Outcome** | 120–180 | Baseline → change → method → timeframe | A percentage with no baseline |
| **What I would do differently** | 100–150 | Honest reflection, specific | "Nothing, it went great" |
| **Artifacts** | — | Screens, diagrams, code, each with a caption | A gallery with no explanation |

### Decision block format

Use this for each of the 2–4 major decisions. It is the core of the format.

```md
### Decision: [short name]

**Options I considered**
- A — [what it would have given, what it would have cost]
- B — [what it would have given, what it would have cost]

**What I chose:** [B]

**Why:** [the constraint that made B correct, in one or two sentences]

**What it cost:** [the tradeoff, stated plainly]

**Result:** [what happened, with a number if one exists]
```

"Why" without "what it cost" is marketing. The tradeoff is what makes it credible.

### Outcome statement format

> Before: `[metric]` was `[value]`.
> After: `[metric]` reached `[value]` in `[timeframe]`.
> Measured by `[method]`, with `[caveat]`.

If you do not have a number, say what changed qualitatively and be explicit that it was not measured. Credibility survives a missing metric; it does not survive a fabricated one.

### Example of the difference

**Weak:** "I redesigned the checkout flow, improving the user experience and increasing conversions."

**Strong:** "Checkout completion was 41% on mobile. Analytics showed 60% of drop-off happened at the address step. I merged address and delivery into one screen and removed two optional fields. Completion reached 54% over six weeks, measured in the same funnel, with no other release in that window."

Same project. One version is a claim; the other is evidence.

---

## About page template

**Length:** 120–180 words. Three paragraphs maximum.

1. **What you do and for whom.** One sentence, no adjectives.
2. **How you work.** One specific practice, with an example. ("I prototype in code before design review, because…")
3. **What you are doing now.** Current focus, availability, what you are looking for.

Then a short list, not a paragraph: 4–6 technologies or domains you genuinely use, in text, not icon-only.

**Voice check:** read it aloud. If it sounds like a LinkedIn summary, rewrite it.

---

## Work card format (index page)

Each card answers three questions in under 20 seconds:

```md
### [Project name]
[One line: what it was]
**My role:** [what you owned]
**Outcome:** [one number or one concrete change]
```

No screenshot-only cards. A recruiter scanning three cards should be able to rank them by relevance without clicking.

---

## Writing rules

| Rule | Why |
|---|---|
| Active voice | "I reduced latency" beats "latency was reduced" |
| One claim per paragraph | Makes skimming possible |
| Numbers with context | "40% faster" means nothing without a baseline |
| No adjective without evidence | "Robust" is a claim; "handles 10k requests per second in load tests" is proof |
| Define jargon on first use | Peers forgive it; recruiters do not |
| Short sentences in headers, longer in body | Headers are scanned, body is read |
| Cut the first sentence of every draft | It is usually throat-clearing |
| Read aloud | Catches tone problems that reading silently hides |

**Banned phrases** (they appear in every generic portfolio):

- "Passionate about creating meaningful experiences"
- "Bridging the gap between design and development"
- "User-centric solutions"
- "Leveraging cutting-edge technology"
- "I wear many hats"
- "Results-driven professional"

If one of these is the most accurate thing you can say, the problem is not the phrase. It is that you have not found the specific claim yet.

---

## Resume alignment

The site and the resume must agree exactly on:

- Job titles
- Company names
- Dates (month and year)
- Education
- Certifications

They may differ in emphasis, but never in fact. Discrepancies are the fastest way to lose trust in a screening call.

**Mapping table** — fill this in and keep it current:

| Site claim | Resume line | Evidence |
|---|---|---|
| `[project outcome]` | `[bullet]` | `[link or metric]` |

---

## STAR mapping for interviews

Every case study should produce three interview stories. If it does not, the case study is missing the parts an interviewer will ask about.

| STAR | Where it lives in the case study |
|---|---|
| **Situation** | Context + Problem |
| **Task** | Constraints + My role |
| **Action** | Decisions |
| **Result** | Outcome + What I would do differently |

Prepare a 90-second version and a 4-minute version of each. The site is the long version; the interview is the compressed one.

---

## Content checklist before publishing

- [ ] The first paragraph states the problem without mentioning the solution.
- [ ] My role is separable from the team's role.
- [ ] Every decision has an option that lost.
- [ ] Every number has a baseline or a caveat.
- [ ] The failure or tradeoff is stated plainly.
- [ ] No banned phrases.
- [ ] Read aloud once, start to finish.
- [ ] Someone who does not know the project can explain it back to you.
