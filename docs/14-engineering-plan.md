# 14 — Engineering Plan

**Status:** ACTIVE for the technology layer — stack chosen by the owner on 2026-11-15 (Next.js). Other sections remain proposals until approved in `16-approvals.md`.

**Stack decision (owner):** Next.js, with server-side rendering available where it earns its place.

---

## 1. What the stack must satisfy

| Requirement | Source | Non-negotiable |
|---|---|---|
| Server-rendered or static HTML for content routes | SEO, LCP | Yes |
| Content validated at build time | P-052 | Yes |
| Minimal client JavaScript | Performance budget | Yes |
| Server-side code for the contact form | P-133, spam and secret handling | Yes |
| Image optimization to AVIF/WebP | P-091 | Yes |
| Free-tier hosting with preview deploys | Budget | Yes |
| Works with JavaScript disabled | NFR-09 | Yes |

---

## 2. Decision

> **Next.js (App Router) + React Server Components + MDX + Tailwind CSS, deployed on Vercel.**

| Layer | Choice | Why |
|---|---|---|
| Framework | Next.js App Router | Server components by default, SSR available without a second framework |
| Rendering | Static by default, SSR only where needed | Fastest pages, server where it matters |
| Content | MDX + Zod validation in a prebuild script | A malformed case study fails CI |
| Styling | Tailwind + CSS custom properties | Tokens in CSS, utilities for composition |
| Images | `next/image` | AVIF/WebP, correct sizes, no layout shift |
| Fonts | `next/font` | Self-hosted, subset, no CLS |
| Forms | Server Action | No API key in the browser, no client-side validation library |
| Testing | Vitest, Playwright, axe-core | Unit, E2E, accessibility |
| CI | GitHub Actions | Lint, types, build, test, Lighthouse |
| Hosting | Vercel | Preview per PR, rollback, free tier |

### Why this over Astro

Astro would ship less JavaScript by default. Next.js was chosen because it is the framework you want on your resume, it keeps React as the primary mental model, and React Server Components close most of the JavaScript gap for a site like this. **That is a legitimate reason.** A portfolio that you cannot explain confidently is worse than one that is 15 kB heavier.

### What we give up

| Cost | Size | Mitigation |
|---|---|---|
| More baseline framework code | ~30–40 kB extra | Server components, no client-side router work, strict bundle budget |
| Framework-specific content pipeline | Medium | A small Zod script in CI does what Astro does natively |
| More concepts to explain in an interview | Low | You will be asked about RSC, so learn it once and write it up |

---

## 3. Rendering strategy

| Route | Rendering | JavaScript sent |
|---|---|---|
| `/` | Static (SSG) | Server components only |
| `/work` | Static | Server components only |
| `/work/[slug]` | Static via `generateStaticParams` | Server components + MDX |
| `/about` | Static | Server components only |
| `/contact` | Static page + Server Action for submission | One small client component for validation states |
| `/api/*` | Route Handler (server runtime) | None |
| `/404` | Static | None |

### SSR, plainly explained

- **SSG** builds the page once, at deploy. Every visitor gets the same ready file. It is the fastest option.
- **SSR** builds the page on each request, on a server. Slower per visit, but the page can use request data (cookies, headers, personalization).
- **The React code is identical.** Only the rendering moment changes.

For a portfolio, no page needs request data, so every page stays static. SSR is enabled and available: switch a route with `export const dynamic = 'force-dynamic'` when, and only when, it genuinely needs per-request data.

**Where the server is already used:** the contact form. A Server Action receives the submission, validates it, and sends the email. The API key never reaches the browser. That is server-side code doing real work, which is what the SSR instinct was pointing at.

---

## 4. Repository structure

```
/
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── work/
│   │   ├── page.tsx
│   │   └── [slug]/page.tsx
│   ├── about/page.tsx
│   ├── contact/page.tsx
│   ├── api/contact/route.ts
│   ├── not-found.tsx
│   ├── sitemap.ts
│   └── robots.ts
├── components/
│   ├── ui/            # Button, Link, Tag, Card, Figure
│   ├── sections/      # Hero, WorkIndex, CaseHeader
│   └── interactive/   # SignatureInteraction, ContactForm ('use client')
├── content/
│   └── work/          # one .mdx per case study
├── lib/
│   ├── content.ts     # loader + Zod schema
│   ├── seo.ts
│   └── analytics.ts
├── scripts/
│   └── validate-content.ts
├── tests/
│   ├── unit/
│   └── e2e/
├── public/
├── .github/workflows/ci.yml
└── docs stay at repo root (this folder)
```

**Rule:** `components/ui` knows nothing about content. `components/interactive` is the only folder allowed `'use client'`.

---

## 5. Content model

Next has no built-in content collections, so the schema is explicit and runs in CI before the build.

```ts
// lib/content.ts
import { z } from 'zod';

const decision = z.object({
  title: z.string(),
  options: z.array(z.object({ label: z.string(), cost: z.string() })).min(2),
  choice: z.string(),
  why: z.string(),
  tradeoff: z.string(),
  result: z.string(),
});

export const workFrontmatter = z.object({
  title: z.string(),
  summary: z.string().max(160),
  role: z.string(),
  timeline: z.string(),
  team: z.string().optional(),
  stack: z.array(z.string()).min(1),
  outcome: z.array(z.object({
    label: z.string(),
    value: z.string(),
    method: z.string().optional(),
  })).min(1),
  cover: z.string(),
  ogImage: z.string().optional(),
  publishedAt: z.coerce.date(),
  draft: z.boolean().default(false),
  decisions: z.array(decision).min(2),
  artifacts: z.array(z.object({
    src: z.string(),
    alt: z.string(),
    caption: z.string(),
  })).default([]),
});
```

`scripts/validate-content.ts` reads every file in `content/work`, parses the frontmatter, and exits non-zero on failure. CI runs it before `next build`.

**Why `decisions.min(2)`:** it makes the decision-led format structural. You cannot publish a gallery.

---

## 6. Component inventory

| Component | Renders on | States | Owner |
|---|---|---|---|
| `Button` | Server | default, hover, focus, active, disabled | P-042 |
| `Link` | Server | hover, focus, visited | P-042 |
| `Tag` | Server | default | P-042 |
| `Card` (work) | Server | hover, focus | P-055 |
| `Section` | Server | — | P-043 |
| `CaseHeader` | Server | — | P-056 |
| `DecisionBlock` | Server | — | P-070 |
| `OutcomeMetrics` | Server | — | P-071 |
| `Figure` | Server | — | P-072 |
| `Prose` | Server | — | P-056 |
| `SignatureInteraction` | Client | idle, active, reduced-motion | P-062 |
| `ContactForm` | Client | idle, invalid, sending, sent, error | P-133 |

Twelve components. Ten of them never reach the browser as JavaScript, because they are server components.

---

## 7. State and data flow

- **No global store.** No Redux, no Zustand, no root provider.
- Server components read content directly from the filesystem at build time.
- The signature interaction owns its own state. One `useState` machine, no context.
- The contact form posts to a Server Action. It does not share state with anything.
- Content is never fetched at runtime.

---

## 8. Build and deploy pipeline

```
push → lint → tsc --noEmit → validate-content → unit tests → next build
     → deploy preview → e2e on preview → lighthouse on preview
     → merge to main → deploy production → smoke test
```

| Gate | Tool | Failure behavior |
|---|---|---|
| Lint | ESLint | Blocks merge |
| Types | `tsc --noEmit` | Blocks merge |
| Content schema | `validate-content.ts` | Blocks merge |
| Unit | Vitest | Blocks merge |
| E2E | Playwright | Blocks merge |
| Accessibility | axe in Playwright | Blocks merge on critical |
| Performance | Lighthouse CI | Blocks merge on threshold miss |

**Branch convention:** `POR-42-short-slug`, so Jira links the PR automatically.

---

## 9. Performance budgets

Measured on a mid-range Android over throttled 4G.

| Metric | Budget | Hard limit |
|---|---|---|
| JS shipped, first load | 110 kB gzip | 150 kB |
| Signature component | 25 kB gzip | 40 kB |
| CSS | 20 kB gzip | 30 kB |
| Fonts, total | 90 kB | 120 kB |
| Above-the-fold transfer | 350 kB | 500 kB |
| LCP | 1.6 s | 2.0 s |
| INP | 120 ms | 200 ms |
| CLS | 0.03 | 0.05 |
| Lighthouse Perf mobile | 95 | 92 |

**Note:** the JS budget is higher than the Astro figure because the framework costs something. It is still small enough to hit a 95 performance score when the pages are static.

---

## 10. Testing strategy

| Layer | What it covers | Count target |
|---|---|---|
| Unit (Vitest) | `readingTime`, `slug`, SEO helpers, schema parsing | 10–15 tests |
| Component (Testing Library) | Contact form states, signature fallback | 5–8 tests |
| E2E (Playwright) | Recruiter path, keyboard path, case study navigation, reduced motion | 6–8 specs |
| Accessibility | axe on every route + one manual screen reader pass | 1 spec + manual |

**The three E2E specs that matter most:**

1. Mobile: land → work → case study → resume download.
2. Keyboard only: skip link → nav → work → case study → contact.
3. Reduced motion: signature interaction renders its fallback and nothing animates.

---

## 11. Security and headers

| Header | Value |
|---|---|
| `Content-Security-Policy` | No `unsafe-inline` for scripts; explicit allowlist for analytics |
| `Strict-Transport-Security` | `max-age=63072000; includeSubDomains; preload` |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Disable camera, microphone, geolocation |

The contact Server Action validates input server-side, rate-limits by IP, and never exposes the mail provider key.

---

## 12. Browser support

Chrome, Edge, Firefox, and Safari last two versions; iOS Safari 16.4+. Graceful degradation, no polyfills.

---

## 13. Observability

| Need | Tool | Cost |
|---|---|---|
| Uptime | UptimeRobot | Free |
| Errors | Sentry free tier | Free |
| Analytics | Plausible or Umami | Free |
| Field performance | Vercel Speed Insights | Free tier |

---

## 14. Sprint 1 technical sequence

| Day | Work | Output |
|---|---|---|
| Mon | Jira, repo init, ESLint, `ci.yml` | Pipeline runs on an empty project |
| Tue | `create-next-app`, base layout, deploy | A real URL renders in production |
| Wed | Color and type tokens in CSS, Tailwind theme | Tokens visible on a test page |
| Thu | Type scale applied to one section | Hierarchy holds at 320 px and 1440 px |
| Fri | Lighthouse CI, review, retro | Budgets enforced from week one |

**Rule:** deploy on day two.

---

## 15. What not to build in v1

- A CMS. MDX in the repo is enough for three case studies.
- A design system documentation site.
- A custom analytics dashboard.
- Internationalization. English only.
- A service worker.
- A/B testing infrastructure.
- Server-rendered pages with no request data.

---

## 16. Engineering risks

| Risk | Mitigation |
|---|---|
| SSR added "because we can" | Every route stays static unless it needs request data; documented per route |
| Bundle creep from the framework | 150 kB hard limit, bundle analyzer in CI, server components by default |
| Signature interaction eats the sprint | Spike first, timebox 4 h, ship without it if over 13 points |
| Content schema too rigid | Add fields, never remove; validate with two studies before the third |
| CI too slow | Under 5 minutes; cache dependencies from day one |
