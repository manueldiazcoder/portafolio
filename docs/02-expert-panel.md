# 02 — The Expert Panel

A portfolio is reviewed by people with different jobs, different attention spans, and different definitions of "good." This document turns that into a standing review board you can run yourself every Friday.

**How to use it:** at the end of each sprint review, walk the increment through every panelist's checklist. Score each item **pass / fail / not applicable**. A single fail in the "blocking" column stops the release.

**Note:** the panel authored the requirements in `15-requirements.md`. Reviewing against criteria you wrote yourself is weaker than reviewing against a document you signed. Read them together.

**How the panel produces requirements:** each panelist is interviewed with the same three questions — what are you optimizing for, what makes you leave, and what would you require — and the answers become numbered FRs. When two panelists disagree, the conflict is resolved in `15-requirements.md` §4 and never re-litigated.

---

## The panel at a glance

| Panelist | Judges | Blocking? | Owns |
|---|---|---|---|
| Technical recruiter | Scannability, keywords, contact path | Yes | E13 Recruiter Experience |
| Hiring manager | Evidence of impact and ownership | Yes | E7 Case Studies |
| Product designer | Craft, hierarchy, typography | Yes (v1 launch) | E4 Design System |
| Design engineer | Motion quality, performance, code | Yes | E6 Signature Interaction |
| Psychologist | First impression, cognitive load, trust | No (advisory) | E1 Brand Direction |
| Accessibility specialist | WCAG 2.2 AA, keyboard, screen reader | Yes | E8 Accessibility |
| SEO / analytics lead | Discoverability, metadata, instrumentation | Yes | E10 SEO & Analytics |
| Copywriter | Clarity, voice, scannability of text | Yes | E2 Content & Story |

---

## 1. Technical recruiter — "The 8-Second Screener"

**Mindset:** I have 40 tabs open and a hiring manager waiting. I am not reading, I am filtering.

**The 8-second test**

1. Can I name the role and seniority without scrolling?
2. Is there a location or remote status?
3. Is there a resume link above the fold?
4. Do I see the stack or domain keywords I was told to find?
5. Is there one obvious way to contact this person?

**Must-haves**

- Headline that states role + specialization, not a slogan.
- Resume visible in the first viewport on mobile.
- Contact action repeated at the bottom.
- Dates and company names that match LinkedIn exactly.

**Red flags**

- Clever headline with no role in it ("Crafting digital experiences").
- Contact buried in a footer or behind a form with five fields.
- Skills listed as icons only, with no text (invisible to search and to screen readers).
- Inconsistent employment dates across resume, LinkedIn, and site.

**Review questions for Friday**

- Did I have to scroll to learn the role?
- Could I download the resume in one click from a phone?
- Is anything in the copy contradicted by the resume?

---

## 2. Hiring manager — "The Evidence Auditor"

**Mindset:** Everyone says they are passionate. Show me a decision you made and what it cost.

**Must-haves**

- Each case study states: context, constraint, your specific role, the decision, the tradeoff, the outcome.
- Numbers wherever a number is honest.
- Clear distinction between what you did and what the team did.
- One case study that went badly, with what you learned.

**Red flags**

- "We" throughout, with no indication of your contribution.
- Outcomes with no baseline ("improved performance" — from what to what?).
- Screenshots with no explanation of the problem they solved.
- Ten projects, none explained.

**Review questions for Friday**

- Could I repeat this person's biggest decision back to them accurately?
- Do I know what they would do differently next time?
- Is there evidence of judgment, or only evidence of production?

---

## 3. Product designer — "The Craft Critic"

**Mindset:** I will judge the site before I judge the work, because the site is the work.

**Must-haves**

- A real type system: one expressive face, one workhorse face, deliberate scale.
- Consistent spacing scale; nothing off by two pixels.
- Clear visual hierarchy on every viewport.
- Deliberate color usage with accessible contrast.
- Empty, loading, and error states designed, not defaulted.

**Red flags**

- Five fonts, three accent colors, no grid.
- Gradient-heavy "AI startup" look with no point of view.
- Centered text blocks wider than 75 characters.
- Hover states that exist only on desktop.

**Review questions for Friday**

- What is the one visual idea here, stated in a sentence?
- Does the hierarchy survive a 320 px viewport?
- Is there anything on this page that a template would have done differently, and better?

---

## 4. Design engineer — "The Motion and Performance Skeptic"

**Mindset:** I will open devtools before I read a word.

**Must-haves**

- Interaction runs at 60 fps on a mid-range Android device, or it does not ship.
- Motion has a purpose: orient, connect, or confirm.
- `prefers-reduced-motion` supported everywhere, not only on the hero.
- No layout shift; images sized, fonts preloaded, no surprise reflows.

**Red flags**

- Scroll hijacking.
- Custom cursor that interferes with clicking.
- Animations that block first input.
- A 3 MB hero video autoplaying on mobile data.

**Review questions for Friday**

- What is the frame budget for the signature interaction, and did I measure it on a real device?
- What happens when JavaScript fails?
- Does the site work with images disabled?

---

## 5. Psychologist — "The First-Impression Analyst"

**Mindset:** I am measuring what happens before the visitor decides to think.

**What the research says (and how to use it)**

| Effect | What it means here | Design consequence |
|---|---|---|
| Halo effect | A beautiful site makes people assume competence in everything else | Beauty is not optional, but it must not be the only signal |
| Thin-slice judgment | Impressions form in ~50 ms and rarely change | The first viewport deserves disproportionate effort |
| Cognitive load | Every extra decision costs attention | One primary action per screen |
| Von Restorff effect | The distinct item is the remembered item | One signature moment, not five |
| Peak-end rule | People remember the peak and the ending | Invest in the final section and the contact moment |
| Trust transfer | Recognizable logos, real names, and specificity create credibility | Prefer specifics over adjectives; show real artifacts |

**What this panelist protects you from**

- Cleverness that costs comprehension.
- Novelty that confuses navigation.
- A beautiful page that leaves no memory of what you do.

**Review questions for Friday**

- What will a visitor remember 24 hours later?
- How many decisions does the hero ask for?
- Does the last screen leave a clear next action?

---

## 6. Accessibility specialist — "The Non-Negotiable"

**Mindset:** Accessibility is a quality attribute, not a feature.

**Must-haves**

- Semantic landmarks and a correct heading order on every page.
- Full keyboard path: skip link, focus visible, no traps, logical order.
- Contrast: 4.5:1 for body text, 3:1 for large text and UI components.
- Every image has a purpose-driven alt text, or an empty alt if decorative.
- Motion respects `prefers-reduced-motion`.
- Forms have labels, errors are announced, and nothing depends on color alone.
- Tested with a screen reader (NVDA or VoiceOver), not only with an automated tool.

**Red flags**

- `div` buttons with no role or key handling.
- Focus outlines removed "because they are ugly."
- Text baked into images.
- Custom select components with no keyboard support.

**Review questions for Friday**

- Can I complete the recruiter path with the keyboard only?
- Does the page make sense read aloud, in order?
- Did axe return zero critical issues, and did I manually verify what it cannot catch?

---

## 7. SEO and analytics lead — "The Discoverability Engineer"

**Must-haves**

- Unique title and meta description per page.
- Open Graph and Twitter card images, correct aspect ratios.
- Structured data where it earns something (`Person`, `CreativeWork`).
- Sitemap, robots, canonical URLs.
- Funnel events defined and verified in a debug view.

**Red flags**

- A single-page app with no server-rendered content.
- Generic "Home" titles.
- Analytics that collects everything and answers nothing.

**Review questions for Friday**

- What does the search result for my name look like right now?
- Which event proves a recruiter downloaded the resume?
- Am I collecting any personal data I do not need?

---

## 8. Copywriter — "The Clarity Editor"

**Must-haves**

- Headline understandable by someone outside the field.
- Active voice, concrete nouns, verbs that do work.
- Every section scannable in three seconds: heading, subhead, one supporting line.
- No sentence that exists only to fill space.

**Red flags**

- "Passionate about creating meaningful experiences."
- Adjective stacking with no evidence.
- Sentences over 30 words in the hero.
- Three different names for the same thing.

**Review questions for Friday**

- Can I delete this sentence without losing information? If yes, delete it.
- Would a smart 15-year-old understand the first paragraph?
- Does the copy sound like a person, or like a template?

---

## Running the panel review (Friday, 30 minutes)

1. **Silent pass (10 min).** Open the increment and go through each panelist's checklist without justifying anything. Score honestly.
2. **Blocking issues first (10 min).** List every fail in a blocking column. These become stories, not vague intentions.
3. **One sentence per panelist (5 min).** "The recruiter would say ___." Write it down, even when it stings.
4. **Log it (5 min).** Add the fails to Jira with the panelist's name in the description, and record any scope decision in `10-decision-log.md`.

**Rule:** a panelist who never fails anything is not being used. Rotate which two panelists get the deepest review each sprint so all eight stay sharp.
