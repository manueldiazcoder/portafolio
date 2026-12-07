# 12 — Design Brief

A brief is not a moodboard. It is a set of constraints that make decisions faster and arguments shorter.

**Status:** P-010 complete 2026-12-04 · direction not yet chosen (P-011)

---

## 1. The claim the design must make

> **"This person has taste, judgment, and the discipline to ship."**

Every visual decision either supports that sentence or competes with it. There is no neutral decoration.

### Brand attributes — P-010, decided 2026-11-16

Five words, ranked. When two of them pull in different directions, the higher one wins — that is what the ranking is for.

| # | Attribute | It means | It forbids |
|---|---|---|---|
| 1 | **Confident** | Big type, clear hierarchy, decisions made and held | Hedging: three font sizes that look almost the same, apologetic copy |
| 2 | **Human** | Plain language, first person, real screenshots of real work | Corporate "we", stock abstraction, claims with no evidence |
| 3 | **Crafted** | Nothing default: every spacing value from the scale, every state designed | Template colors, values chosen by eye, an unstyled 404 |
| 4 | **Technical** | Visible structure: grids, tokens, monospace accents, measured results | Decorative complexity hiding thin substance |
| 5 | **Clever** | One idea per page that rewards a second look | Jokes that cost clarity — principle 1 in §2 outranks it |

**Rejected:** `serious` (reads as dull, and it fights `clever`), `honest` (already carried by `human`).

**P-010 progress:** attributes ✅ · anchor reference ✅ (`references/04-Dec-26_13:36:40_886x482.png`, scope changed 2026-12-04) · one-sentence visual idea ✅

---

## 2. Design principles

Five, ranked. When two conflict, the higher one wins.

| # | Principle | What it means in practice | What it forbids |
|---|---|---|---|
| 1 | **Clarity before cleverness** | A stranger understands the page in 10 seconds | Novel navigation, hidden content, mystery meat links |
| 2 | **One idea, executed** | A single visual concept carried through type, layout, and motion | Five small effects instead of one strong one |
| 3 | **Typography does the work** | Hierarchy, rhythm, and personality come from type | Hero images as a substitute for composition |
| 4 | **Motion is explanation** | Animation clarifies sequence, connection, or state | Ambient motion, decorative parallax, idle animation |
| 5 | **Density with air** | Information-dense content, generous whitespace | Cramped grids and, equally, empty pages with one word |

---

## 3. Visual direction — choose one, deliberately

Fill this in during P-011. Each direction is a set of commitments, not a mood.

| Direction | Signals | Risk | Best if |
|---|---|---|---|
| **Editorial** | Large serif display, strict grid, asymmetric layout, restrained color | Can read as a magazine, not a product builder | Your strength is writing and systems |
| **Technical** | Monospace accents, visible structure, data-forward, near-monochrome | Can read as cold or unfinished | Your strength is engineering depth |
| **Warm minimal** | Humanist sans, soft neutrals, one saturated accent, generous spacing | Can read as a template | Your strength is product design and collaboration |

**Chosen direction:** `[TBD — Sprint 1]`

### Anchor reference — 2026-12-04

`references/04-Dec-26_13:36:40_886x482.png` — supplied by the Product Owner as **the** structural reference for the first view, replacing the 20-reference moodboard.

**What it gives:**

| Element | In the reference | Our version |
|---|---|---|
| Canvas | Near-black | Same — one dark base, per §5 |
| Accent | Violet, used on logo dot, Sign up, Try for free, chat border | **One** accent, violet (or our own) |
| Nav | Wordmark left · 4 center links · action right | Wordmark · Work · About · Contact · **Download CV** |
| Hero, left | Portrait card → promise paragraph → two CTAs | Portrait card → **H1 promise** → *View work* (primary) + *Download CV* (secondary) |
| Hero, right | Large interactive card (chat) | Case-study preview **or** the AI chat |

**What it does not give — and we keep from this brief instead:**

- **An H1.** The reference has no headline; its pitch is a small paragraph. §2 principle 3 says typography does the work — we keep the headline.
- **A single accent.** Its Send button is green, a second accent. §5 allows one.
- **SaaS furniture.** Pricing, Log in, Sign up have no equivalent on a portfolio.

**Scope note:** P-010's *"moodboard of 20 references"* was replaced by this single anchor on **2026-12-04** by the Product Owner. Recorded in `05-backlog.md` and on POR-22.

**The one-sentence visual idea:** *A dark split-screen portfolio where the promise sits left, live proof sits right, and a single accent ties them together.*  
> Chosen 2026-12-04 (option B).
> Example shape: "A technical editorial site where the grid is visible and the type does the talking."

---

## 4. Typography

| Decision | Requirement |
|---|---|
| Display face | One expressive typeface; distinctive at 48 px and above |
| Text face | One highly legible workhorse; excellent at 16–18 px |
| Maximum families | 2 |
| Scale | 5–6 steps, fluid between 320 px and 1440 px |
| Body size | 17–19 px on desktop, never below 16 px |
| Line length | 45–75 characters |
| Line height | 1.5–1.65 for body, 1.05–1.2 for display |
| License | Must permit web embedding; verify before design lock |
| Fallback | A system stack that does not cause a visible reflow |

**Loading rules:** subset to the characters used, preload only the face visible above the fold, `font-display: swap` unless the swap is visually worse than a brief invisible period.

---

## 5. Color

| Role | Requirement |
|---|---|
| Background | One base, optional one alternate for section separation |
| Text | At least 4.5:1 on every background it appears on |
| Accent | One. Used for links, focus, and one emphasis per screen |
| Semantic | Success, warning, error — only if the site has states that need them |
| Dark mode | Out of scope for v1 unless it costs under four hours |

**Contrast gate:** every pair is validated before the token is merged. A beautiful palette with one failing pair is a failing palette.

---

## 6. Layout

- **Grid:** 12 columns desktop, 6 tablet, 4 mobile. Gutters from the spacing scale, not arbitrary values.
- **Max content width:** 65–75 characters for prose; wider for case study artifacts.
- **Spacing scale:** 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. No values outside the scale.
- **Breakpoints:** 320, 480, 768, 1024, 1280, 1536.
- **Vertical rhythm:** sections separated by 64–128 px, never by a fixed pixel value chosen by eye.

---

## 7. Motion

### Rules

1. **Purpose test.** Every animation answers: does it orient, connect, or confirm? If not, delete it.
2. **Duration.** 120–200 ms for UI feedback; 300–600 ms for transitions; nothing above 800 ms except the signature moment.
3. **Easing.** One ease-out for entrances, one ease-in-out for movement. No bounce, no elastic.
4. **Interruptible.** A user input must be able to cancel any animation immediately.
5. **Reduced motion.** `prefers-reduced-motion: reduce` removes all non-essential motion, and the page still communicates everything.

### Tokens

| Token | Value | Use |
|---|---|---|
| `motion-fast` | 120 ms | Hover, focus, toggle |
| `motion-base` | 200 ms | Panels, menus, state changes |
| `motion-slow` | 400 ms | Section transitions |
| `ease-out` | `cubic-bezier(0.16, 1, 0.3, 1)` | Entrances |
| `ease-in-out` | `cubic-bezier(0.65, 0, 0.35, 1)` | Movement |

---

## 8. Signature moment brief

One. Fill this in before building anything.

```md
**What it is:** [one sentence]

**Why it exists:** [what it communicates that static layout cannot]

**Where it appears:** [hero / work index / case study / transition]

**Interaction model:** [scroll-driven / pointer / time-based / input]

**What the user understands after experiencing it:** [one sentence]

**Performance budget:** [frame budget, JS budget, no layout shift]

**Fallback for reduced motion:** [the equivalent experience]

**Fallback for no JavaScript:** [the static equivalent]

**How I will know it worked:** [measurement]
```

**Budget:** ≤ 60 kB of JavaScript for the interaction, 60 fps on a mid-range Android, zero CLS, and a fallback that is not "it just doesn't move."

---

## 9. Anti-patterns

Reject on sight:

- Custom cursors that interfere with clicking or hide the system focus.
- Scroll hijacking that changes the expected scroll speed.
- Text that fades in on scroll and is invisible to anyone who scrolls fast.
- Autoplaying video with sound, or any autoplay video over 1 MB.
- Three accent colors competing above the fold.
- Icon-only skill grids.
- Gradient mesh backgrounds with no relationship to the content.
- Loading screens for a three-page site.
- A hamburger menu on desktop.
- "Scroll to explore" as the only instruction.

---

## 10. Asset checklist

- [ ] Display and text typefaces licensed and self-hosted or legally embedded.
- [ ] Favicon set: 32, 180 (apple-touch), 512.
- [ ] OG image template, 1200×630.
- [ ] Social avatar consistent with the wordmark.
- [ ] Case study imagery exported at 1×, 2×, AVIF and WebP.
- [ ] All images have dimensions defined to prevent layout shift.
- [ ] One decorative element maximum, and only if it earns its place.

---

## 11. Review rubric

Score each 1–5 during the sprint review. Anything below 3 is a blocking issue for launch.

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| **Distinctiveness** | Could be a template | Has one recognizable choice | Unmistakably this person |
| **Hierarchy** | Everything competes | Clear order on desktop | Clear order at 320 px too |
| **Craft** | Visible misalignment | Consistent spacing and type | Details hold up under inspection |
| **Restraint** | Five ideas fighting | One idea, mostly | One idea, perfectly |
| **Accessibility** | Fails contrast or keyboard | Passes automated checks | Passes manual testing too |
| **Performance** | Feels slow on mobile | Meets budget in lab | Meets budget on a real device |

---

## 12. Hero and element placement

Where each element goes and how big it is. Added 2026-12-04. This is direction-independent — it holds whatever direction §3 ends up choosing.

### The 10-second contract

A recruiter gives the page ten seconds and asks three questions: **who is this, what level, where is the proof.** Everything above the fold exists to answer those three, in that order.

### Desktop hero — 1440 px, 12-column grid

| Zone | Contents | Size |
|---|---|---|
| Nav (64–72 px) | Wordmark left · Work · About · Download CV · availability dot | 15–16 px |
| Eyebrow | **Portrait, circular, 40–48 px** + role + location + timezone | 14–15 px, uppercase, 0.08em tracking |
| H1 | The promise, two lines maximum | 56–72 px desktop, 36–40 px mobile, line-height 1.05–1.15 |
| Sub | One sentence: what you build, for whom, with proof | 18–20 px, max 60 characters |
| CTA row | **Primary:** View selected work · **Secondary:** Download CV (PDF) | Primary 48 px tall |
| Proof strip | Three measured facts (LCP, accessibility score, case-study count) | 14–15 px, monospace |

**Rule:** exactly one primary CTA. Two equal buttons means no decision was made.

### Where the photo goes

| Placement | Size | Why |
|---|---|---|
| **Eyebrow avatar** in the hero, next to the role | 40–48 px desktop, 36 px mobile, 1:1 | Face visible in under a second without competing with the headline |
| **About section** — the big one | 240–320 px, 4:5 | This is where a person becomes a person |
| **OG / social image** | 1200×630 | What a recruiter sees when the link is shared in Slack or WhatsApp |
| **Never** | — | Full-bleed portrait behind the headline · text over a face · a photo larger than the H1 |

**Photography rules:** plain background, natural light, looking at the camera, no stock office. Export AVIF + WebP at 1× and 2×, always with explicit width and height (CLS budget).

**Why the face is small:** §2 principle 3 — *typography does the work*. A large portrait turns the hero into a poster and pushes the claim into second place. The face earns trust; the type makes the claim.

### Section order — the 90-second path

1. **Hero** (10 s) — who, what, proof, CTA
2. **Proof strip** (5 s) — numbers, stack, or logos
3. **Selected work** (40 s) — three case studies, outcome metric first
4. **How I work** (15 s) — optional, three steps, no more
5. **About** (20 s) — the large portrait, the story, the stack
6. **Contact** (15 s) — two-field form, email, GitHub, LinkedIn
7. **Footer** — CV PDF, timezone, availability, last updated

### The AI chat — scope gap

⚠️ **Not in the backlog.** Verified 2026-12-04: no story in `05-backlog.md` or `../tools/jira-import/backlog.csv` mentions a chat, assistant, or AI. It needs a story before it can be built.

**Placement:** fixed bottom-right, 48–56 px trigger, appears after 15 s or 30 % scroll, **never auto-opens**.

**Rules if it ships:**

- Curated knowledge base (case studies + CV), not free conversation
- Human fallback visible at all times (email link)
- Every answer cites the case study it came from
- Latency under 2 s, or it becomes a liability
- Cost ceiling written into `09-risk-register.md`

**Recruiter risk:** one wrong answer in front of a hiring manager costs more than no chat at all.

---

## 13. The final question

> **If a designer screenshots this page and posts it with no context, does it still look intentional?**

If the answer is no, the design is not finished. That is the standard the "special" claim requires.
