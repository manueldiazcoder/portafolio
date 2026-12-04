# 13 — Fact Base

The single source of truth for every claim that appears on the site. If the site says it, it must be traceable to this file.

**Rule:** the site, the resume, and LinkedIn must agree on facts. They may differ in emphasis, never in numbers or dates.

**Extracted from:** `Juan_Manuel_Díaz_Burbano_Hoja_de_Vida_2026-10-16.pdf`, `linkedInProfile.pdf`
**Last updated:** 2026-11-15

---

## Identity

| Field | Value | Notes |
|---|---|---|
| Legal name | Juan Manuel Díaz Burbano | Long; reserve for legal documents |
| Public name | **Manuel Díaz** | Shorter, matches LinkedIn and the `manuelcoder` handle |
| Title | Full Stack Developer | Java/Spring Boot + Angular/React |
| Location | Cali, Valle del Cauca, Colombia | Show it; recruiters filter by country |
| Time zone | GMT-5 (COT) | Mention overlap with US Eastern |
| Email | manuelcoder@hotmail.com | Works, but a `@manuelcoder.dev` domain reads better |
| Phone | +57 316 046 1056 | **Do not publish.** Email and LinkedIn only |
| LinkedIn | linkedin.com/in/manuelcoder | Link from the hero |
| GitHub | ✅ `github.com/manueldiazcoder` | Verified 2026-12-04: 16 repos, profile README, LinkedIn + email, SSH push works from this machine. **Open:** profile is Spanish-only and has no portfolio link — see §6 |
| Domain | `[TBD]` | Buy in Sprint 1 |

---

## Positioning (decided in Sprint 0)

> **Full Stack Developer.** I take products from messy requirements to a deployed, documented system — Java and Spring Boot on the back end, Angular and React on the front, from the first diagram to the deploy.

**One-line version for the hero:**
> I own the whole cycle: requirements, architecture, code, deploy, and what happens after.

**Proof line:**
> Shipped an end-to-end tourism platform: 7 PostgreSQL schemas, 60+ versioned migrations, 7 documented API endpoints, containerized and deployed.

---

## Experience timeline (canonical)

| Period | Role | Organization | Evidence available |
|---|---|---|---|
| Sep 2025 – present | Freelance Full Stack Developer & AI consultant | ManuelCoder | 3 projects delivered end to end |
| Oct 2025 – present | Founder and developer | Plataforma Turística | Architecture, DB design, API spec, Docker |
| Jan 2022 – present | Property operations manager | Fincas Campestres del Lago Calima | Client coordination, incident response, vendor management |
| Jul 2021 – Jan 2022 | Logistics assistant | Molpack (COMOLSA) | 30% faster dispatch, zero inventory errors over 6 months |
| Nov 2020 – Jul 2021 | Full-stack developer (project) | Sports tournament system | PHP, MySQL, Slim, Ionic, Angular |

⚠️ **Fix before publishing:** the CV says Molpack started in **July 2021**; LinkedIn says **August 2021**. Pick one and make both match.

---

## Projects and publishability

| # | Project | Stack | Outcome evidence | Publishable? | Risk |
|---|---|---|---|---|---|
| 1 | Plataforma Turística | Java, Spring Boot, Angular, PostgreSQL, Flyway, Docker | 7 schemas, 60+ migrations, 7 API endpoints, Clean Architecture | **Yes** — own venture | No user metrics yet; must be framed as architecture depth |
| 2 | AI Assistant | React, TypeScript, Tailwind, Vite, Vercel AI SDK | Multi-model adapter pattern, demo mode without API key, automated tests | **Yes** | Thin outcome; strong as a "decisions" story |
| 3 | Real Estate Management | Express, Node, Angular, TypeScript, JWT, Leaflet | JWT auth, lazy loading, interactive maps | **Check** — client work, possible NDA | Needs redaction or a fictionalized variant |
| 4 | Sports Tournament System | PHP, MySQL, Slim, Ionic, Angular | REST API, bcrypt, prepared statements | **Yes** — 2020/21 work | Oldest; use as the "how I learned" story |

**Missing across all four:** a measurable product outcome (users, time saved, conversion, uptime). This is the biggest content risk in the project. Mitigation: measure what exists (schema size, query performance, bundle size, test coverage, deploy time) and be explicit about what was not measured.

---

## Skills, verified by projects

| Area | Verified by |
|---|---|
| Java, Spring Boot | Plataforma Turística |
| Angular, TypeScript | Plataforma Turística, Real Estate system |
| React, Vite, Tailwind | AI Assistant |
| Node.js, Express | Real Estate system |
| PHP, Slim, Laravel | Sports tournament system |
| PostgreSQL, MySQL, SQL Server | Plataforma Turística, tournament system |
| Docker, Linux, CI/CD | Plataforma Turística, GitHub Actions |
| Testing (unit, integration, E2E) | AI Assistant |
| AWS (Cloud Practitioner Essentials) | Certification |
| Scrum, Jira, Azure DevOps | Certification and practice |

**Do not list** something you cannot answer a follow-up question about. The list above is the safe set.

---

## Inconsistencies found

| # | Issue | Where | Action |
|---|---|---|---|
| 1 | **English level: B1 vs Elementary** | CV says B1 with advanced reading/writing; LinkedIn says Elementary | This is the most serious one. Decide the honest level and make both match |
| 2 | Molpack start date: July vs August 2021 | CV vs LinkedIn | Pick one |
| 3 | Name: Juan Manuel Díaz Burbano vs Manuel Díaz | CV vs LinkedIn | Use "Manuel Díaz" publicly, consistently |
| 4 | "Scrum Master Profesional" as a top skill | LinkedIn | A certificate is not a profession. Soften the claim |
| 5 | No GitHub link anywhere | Both | A developer portfolio without GitHub is a red flag. Create or clean one |
| 6 | No metrics on any dev project | Both | Decide what to measure before writing the case studies |

**Why this matters:** the hiring manager panelist in `02-expert-panel.md` checks exactly this. One contradiction in a screening call costs more trust than a missing certificate.

---

## Claims to use

- "Full stack across Java/Spring Boot and Angular/React"
- "I own the full cycle: requirements, architecture, code, deploy"
- "I document what I build" (60+ versioned migrations, OpenAPI spec)
- "I reduced dispatch time by 30% and held zero inventory errors for six months" (Molpack)
- "Clean Architecture, SOLID, and a real database design" (Plataforma Turística)

## Claims to avoid

- Any seniority label. State the years and the work; let the reader judge.
- "5 years of experience." The honest number is complex; a number you have to explain is a liability.
- "Native English" or an unqualified "B1" until the level is settled.
- "Scrum Master" as a title.
- Any metric you cannot source.
