# 18 — How code moves: GitHub Flow

**Status:** active from 2026-12-06
**Owner:** the Product Owner approves the rules; the analyst applies them.

---

## Which flow this is (and which it is not)

You asked for *"git flow like pro experts do."* The name matters, because there are two things called similar names:

| | **Git Flow** (Driessen, 2010) | **GitHub Flow** — what we use |
|---|---|---|
| Branches | `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` | `main` + short-lived `feature/*` |
| Release cycle | Versioned software (v1.2 → v1.3) | Ship continuously |
| Extra ceremony | Cut a release branch, merge back to `develop` | None |
| Right for | Libraries, apps you ship in versions | **A website you deploy on every merge** |

Classic Git Flow carries `develop` and release branches because it was written for versioned products. A portfolio site has no versions to cut. **GitHub Flow is what most product teams actually run today**, and it is what you described: *a branch for a new feature or a new task.*

---

## The rules

1. **`main` is always deployable.** Nothing broken is ever merged into it.
2. **Every story gets its own branch.** Name it `<type>/<short-slug>`:
   - `feat/por-23-visual-directions`
   - `feat/por-24-typography`
   - `docs/decision-2-audience`
   - `fix/typecheck-layout-props`
3. **One story, one branch.** When the story closes, the branch is deleted.
4. **Nothing merges without a pull request** — even when you are the only person on the team.
5. **CI must be green before merge.** Lint, typecheck and build run on every PR; red means no merge.
6. **The PR body answers three questions:** which story, what changed, how it was verified.

### Why a solo developer still uses PRs

- It forces you to write down *what* and *why* before you forget.
- It gives you a diff to re-read with fresh eyes — the cheapest code review that exists.
- It is the workflow an interviewer will assume you already know.
- The preview URL gives you the change on a real device before it is production.

---

## What runs automatically vs what needs a click

| Step | Who does it |
|---|---|
| Push a branch | Analyst |
| CI on the branch (lint, typecheck, build) | GitHub Actions, automatic |
| Open the pull request | **You** — GitHub shows a yellow *"Compare & pull request"* banner; one click |
| Read the diff, approve, merge | **You** |
| Delete the branch after merge | **You** (GitHub offers a checkbox) |

> **To remove two of those clicks:** install the `gh` CLI and sign in once with a device code. Then pull requests, CI status and merges can be run from here instead of the browser. Say the word and I will set it up.

---

## Branch lifecycle

```
main ────────────────────────────────────────────●─── (always deployable)
                                                 │
        ┌── feat/por-24-typography ──────────────┤
        │        commit · commit · commit        │ merge (squash)
        │        CI green ──────────────────────►│
        └────────────────────────────────────────┘
```

- Branch off `main` **at the moment the story starts**, not before.
- Rebase or merge `main` back in only if a conflict appears — do not do it for habit.
- After merge: **delete the branch**. Stale branches rot and lie about what is live.

---

## When this starts

The rules above are active now for **story work**. Process documents about the workflow itself (this file) go straight to `main` — describing the rules is not the work.

**First branch shipped:** `docs/restructure-folders` — merged as **PR #1** on 2026-12-07. CI ran twice and passed twice: 31 s on the pull request, 28 s on the merge commit.

**Next branch:** **POR-23 — Produce two visual directions**, scheduled Wednesday 2026-12-09.
