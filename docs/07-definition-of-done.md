# 07 — Definition of Ready & Definition of Done

These two documents are the contract you make with yourself. They are the reason Scrum on a solo project produces finished work instead of a board full of almost-done cards.

---

## Definition of Ready (DoR)

A story can enter a sprint only when all of these are true.

### Value

- [ ] The story states a user, a want, and a "so that."
- [ ] The value is traceable to an objective in `00-project-charter.md` §3.
- [ ] If it were cut, someone would notice.

### Clarity

- [ ] Acceptance criteria are written and testable by someone who is not you.
- [ ] The design decision is made, or the story explicitly includes making it.
- [ ] The content is written, or the story explicitly includes writing it.
- [ ] No unresolved `[TBD]` in the description.

### Size

- [ ] Estimated at 8 points or less.
- [ ] No more than two genuine unknowns.
- [ ] If the unknowns could change the approach, a spike exists first.

### Dependencies

- [ ] Required assets exist or have their own story.
- [ ] No dependency on an external person without a date.

**Test:** could you hand this story to a competent stranger and get what you expected? If not, it is not Ready.

---

## Definition of Done (DoD) — Story

A story is Done when every line is true. Not "mostly true."

### Build

- [ ] Acceptance criteria verified one by one, in writing.
- [ ] Works at 320 px, 768 px, 1024 px, and 1440 px.
- [ ] No console errors or warnings introduced.
- [ ] Code reviewed by you in a PR, even when you are the only reviewer. The diff is the review.
- [ ] No commented-out code, no `TODO` without a linked issue.

### Design

- [ ] Matches the design system tokens; no ad-hoc values.
- [ ] All interactive states present: default, hover, focus, active, disabled, loading.
- [ ] Copy reviewed against `11-content-templates.md` writing rules.
- [ ] Visual check in both a light and a dark environment (or the chosen theme, consistently).

### Accessibility

- [ ] Keyboard operable end to end.
- [ ] Focus visible and not obscured.
- [ ] Accessible name on every interactive element.
- [ ] Images have meaningful alt text or empty alt when decorative.
- [ ] No information conveyed by color alone.
- [ ] `prefers-reduced-motion` respected, if the story animates anything.

### Performance

- [ ] No new render-blocking resource without a measured justification.
- [ ] New images are compressed, correctly sized, and lazy-loaded below the fold.
- [ ] Bundle size change noted; no new dependency over 20 kB without a decision entry.

### Measurement

- [ ] Analytics event added, if the story changes a funnel step.
- [ ] Metadata updated, if the story adds or changes a route.

### Evidence

- [ ] Screenshot or recording attached to the Jira issue (desktop + mobile).
- [ ] A link to the preview deployment.
- [ ] One sentence in the issue: "What I would do differently."

That last line is not bureaucracy. It is the raw material for your case studies.

---

## Definition of Done — Epic

- [ ] Every story in the epic meets the story DoD.
- [ ] The epic outcome is demonstrable in one sentence, on a real device.
- [ ] The relevant panelist from `02-expert-panel.md` has reviewed it and has no blocking issues.
- [ ] Documentation updated: `../README.md`, decision log, and any affected doc.
- [ ] Nothing in the epic contradicts the product vision.

---

## Definition of Done — Release

### Quality gates (all blocking)

| Gate | Threshold | Verified by |
|---|---|---|
| Lighthouse Performance (mobile) | ≥ 95 | CI |
| Lighthouse Accessibility | 100 | CI |
| Lighthouse Best Practices | 100 | CI |
| Lighthouse SEO | 100 | CI |
| LCP (throttled 4G) | < 2.0 s | WebPageTest |
| INP | < 200 ms | Field or lab data |
| CLS | < 0.1 | CI |
| axe critical issues | 0 | CI + manual |
| Manual keyboard pass | Complete | You, on two devices |
| Screen reader pass | Complete | NVDA or VoiceOver |
| Broken links | 0 | Crawler |
| Console errors in production | 0 | Manual |
| Placeholder text (`lorem`, `TODO`, `TBD`) | 0 | Search |

### Content gates

- [ ] Every page has a title and a description.
- [ ] Every page has an OG image that renders correctly in two preview tools.
- [ ] Resume is current, under 2 MB, and has a text layer.
- [ ] Contact method works from a phone, tested by sending a real message.
- [ ] No claim without evidence.

### Operational gates

- [ ] Rollback path documented and tested once.
- [ ] Uptime monitoring active.
- [ ] Analytics events verified in debug mode.
- [ ] Domain, SSL, and redirects correct (`www` vs apex, http → https).
- [ ] Sitemap submitted.

---

## The "would I show this" test

Before any release, answer honestly:

> **Would I send this URL, unprompted, to the most senior person I have worked with?**

If the answer is "yes, but," the "but" is a blocking issue. Write it down and fix it or accept it in a decision entry.

---

## Quality debt policy

Sometimes you ship with a known gap. That is allowed, under three conditions:

1. It is written in the issue as **known debt**, with the impact.
2. A follow-up story exists in the backlog with a priority.
3. It does not violate an accessibility or performance gate. Those are not debts, they are defects.

---

## Anti-patterns

| Anti-pattern | What it looks like | Correction |
|---|---|---|
| Done means "it compiles" | Card moved on Friday, nothing verified | Walk the acceptance criteria in the review |
| Self-review as a formality | PR approved in 30 seconds | Read the diff out loud, one file at a time |
| Testing only in devtools | Works at 1440 px in Chrome | One real phone, every sprint |
| A11y at the end | "We'll do an accessibility pass" | Check it in the story DoD |
| Metrics by vibes | "It feels faster" | Numbers in the issue, or it did not happen |
