# 17 — The Expert Method

A repeatable way to make any decision on this project. Use it for the headline, the colors, the case study structure, the signature interaction, and anything else that costs more than an hour.

**The core idea:** no single element should satisfy every expert. **Assign each element to the expert who owns it.** When one element tries to do everything, it does nothing.

---

## 1. The seven lenses

| Lens | The question it asks | Optimizes for | Vetoes |
|---|---|---|---|
| **Recruiter** | Can I find the role, the proof, and the resume in 8 seconds? | Triage speed | Missing facts, buried contact |
| **Psychologist** | What will they remember tomorrow? | First impression, memory | Too many choices, contradictions |
| **UI designer** | Does this look like it was made on purpose? | Craft, hierarchy | Arbitrary values, undesigned states |
| **UX designer** | Does anyone get lost? | Absence of friction | Dead ends, hidden actions |
| **Software engineer** | Would I trust this person with production? | Technical credibility | Unmeasured claims, heavy payloads |
| **Marketer** | Why should I care, and why you? | Differentiation | Generic claims, no positioning |
| **Storyteller** | Is there a person in this sentence? | Memory, emotion | Abstraction, corporate voice |

---

## 2. The priority order

When two lenses disagree, the order is fixed. Without a fixed order, every review becomes an argument.

### Floors — never traded

1. **Truth.** Every claim is traceable to `13-fact-base.md`.
2. **Accessibility.** WCAG 2.2 AA is a floor, not a feature.
3. **Performance.** A budget you can measure, not an intention.
4. **Privacy.** No data you do not need.

### Ranking — when the floors are met

1. **Comprehension** beats everything. If they do not understand, nothing else matters.
2. **Credibility** beats craft. A beautiful page that is not believed is a poster.
3. **Craft** beats memorability. Details signal competence before delight does.
4. **Memorability** beats novelty. One thing they remember is worth more than five things they notice.
5. **Novelty** is last. It is a byproduct, never a goal.

---

## 3. The procedure — 20 minutes per decision

1. **State the decision as a question.** "What is the hero headline?" not "work on the headline."
2. **Write the constraint.** What cannot change: the audience, the facts, the budget, the deadline.
3. **Run the seven questions.** One line each. If an answer is "I don't know," that is the finding.
4. **Separate the layers.** Most decisions are several decisions wearing one coat (see §4).
5. **Generate options, each with a strategy and a risk.** An option without a stated risk is a preference, not a proposal.
6. **Test against the vetoes.** Any option that trips a veto is deleted before discussion.
7. **Write the decision** with the reason, the tradeoff, and the condition that would reverse it. One entry in `10-decision-log.md`.

**Timebox:** if the decision is still open after 20 minutes, it is not a decision, it is a missing fact. Go find the fact.

---

## 4. The layer map

Every section of the site is a stack of layers, and each layer belongs to one expert.

### The hero

| Layer | Owner | Job | Example |
|---|---|---|---|
| Eyebrow | Recruiter | Role, location, availability | `FULL STACK DEVELOPER · CALI, COLOMBIA · REMOTE` |
| Headline | Storyteller + psychologist | One memorable human sentence | `I spent four years keeping properties running. Now I build the software.` |
| Proof line | Hiring manager + engineer | Numbers that make the claim believable | `Seven schemas. Sixty migrations. One platform in production.` |
| Primary action | UX designer | One obvious next step | `Download resume` |
| Secondary action | UX designer | Depth for the curious | `See the work` |
| Type and rhythm | UI designer | Hierarchy that survives 320 px | Scale, spacing, contrast |

**Why this works:** each layer has one job, so no layer has to compromise. The recruiter's facts do not weaken the story, and the story does not hide the facts.

### The case study card

| Layer | Owner | Job |
|---|---|---|
| Project name | Recruiter | Recognition and search |
| Problem line | Storyteller | Context in one clause |
| Role | Hiring manager | Ownership, explicitly |
| Outcome | Hiring manager | One number, with a baseline |
| Visual | UI designer | Craft signal |

### The About section

| Layer | Owner | Job |
|---|---|---|
| First sentence | Recruiter + marketer | What you do and for whom |
| Second paragraph | Storyteller | One specific practice, with an example |
| Third paragraph | Hiring manager | Current focus and availability |
| Skills list | Recruiter | Searchable text, never icons only |

---

## 5. The decision card

Copy this for every decision that costs more than a day. It goes in `10-decision-log.md`.

```md
### Decision: [the question]
**Constraint:** [what cannot change]
**Recruiter:** [one line]
**Psychologist:** [one line]
**UI:** [one line]
**UX:** [one line]
**Engineer:** [one line]
**Marketer:** [one line]
**Storyteller:** [one line]

**Options**
- A — strategy: [ ] · risk: [ ]
- B — strategy: [ ] · risk: [ ]
- C — strategy: [ ] · risk: [ ]

**Chosen:** [ ]
**Because:** [the priority order, not taste]
**Cost accepted:** [what gets worse]
**Revisit if:** [condition]
```

---

## 6. Worked example — why the first three headlines failed

| Headline | What it violated |
|---|---|
| "I take products from requirements to deployment" | **Psychologist:** describes a process, not a person. Nothing to picture, nothing to remember. |
| "Full Stack Developer — Java, Spring Boot, React" | **Storyteller:** it is a label, not a sentence. It belongs in the eyebrow, where the recruiter can scan it. |
| "I build and ship full-stack products for small teams" | **Marketer:** true of ten thousand people. No differentiation, so no reason to choose you. |

The fix was not a better sentence. It was **separating the layers**: the label moved to the eyebrow, the numbers moved to the proof line, and the headline was freed to be human.

That is the method in one example. When an element feels impossible to get right, it is usually two elements pretending to be one.

---

## 7. Applying it

Before any decision over one day of work:

- [ ] The decision is written as a question.
- [ ] All seven lenses have a one-line answer.
- [ ] The layers are separated.
- [ ] Every option has a strategy and a risk.
- [ ] No option trips a floor.
- [ ] The priority order chose the winner, not preference.
- [ ] The decision is logged with what it costs.

---

## 8. What this protects you from

- **Designer's paralysis:** craft has a rank, so "not good enough yet" has a stopping point.
- **Recruiter-driven blandness:** facts live in a layer, so the whole page does not become a resume.
- **Engineer's minimalism:** performance is a floor, not an aesthetic.
- **Endless review:** the priority order ends the argument at the same place every time.
