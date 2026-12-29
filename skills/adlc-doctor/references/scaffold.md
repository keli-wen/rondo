# adlc-doctor: init (proportional ADLC scaffold)

Read this — together with `references/contracts.md` — when a repository has little or no ADLC setup yet and the user wants to transform it into an agent-native repository. Build only the transparent scaffolds the repo's real surface earns; never dump empty boilerplate or hidden prompt hacks.

## 1. Survey the repo first (read-only)

Inspect the repository before proposing any file:

1. **Shape & stack**: language(s), package manager, single package vs. monorepo, library/CLI vs. web/mobile UI vs. backend service.
2. **Existing truth**: `README*`, `CONTRIBUTING*`, CI workflows (`.github/workflows/*`), linters/formatters, test commands, existing `docs/` or ADRs, and any partial `AGENTS.md` / `CLAUDE.md` / `GEMINI.md`.
3. **Real risk surfaces**: persisted schemas or migrations, auth/privacy boundaries, external API spend, deployment pipelines, or multi-surface compatibility contracts.

Do not invent rules the repo does not actually have. Every invariant and command you scaffold must trace back to an observed file, script, or explicit user decision.

## 2. Choose the proportional scaffold set

Follow `references/contracts.md` §1 — separate functions, never check off filenames:

| Repo maturity | Recommended starter scaffold | Defer until earned |
|---|---|---|
| **Small lib / CLI / docs / skill pack** | `AGENTS.md` (with `CLAUDE.md -> AGENTS.md` if the team uses Claude Code), `contexts/CONTEXT_MAP.md`, `verify/README.md` cataloging real runnable commands | `WORKFLOW.md`, `REVIEW.md`, `SIMPLIFY.md`, `DESIGN.md` |
| **Active application / service / multi-module repo** | Above, plus `WORKFLOW.md` (tiered fast-vs-PR gates + `1 + 1` convergence) and a `< 60`-line `REVIEW.md` grounded in the repo's actual failure modes | `SIMPLIFY.md` (keep 2–3 subtraction rules inside `REVIEW.md`), `DESIGN.md` (only if user-facing UI exists) |
| **Multi-contributor / high-risk product with UI** | All five functions cleanly separated, including `DESIGN.md` for user-facing surfaces and isolated `smoke` entries in `verify/README.md` | Extra docs without a distinct reader or trigger |

Present this exact file plan (what each file owns, what stays omitted and why) and confirm with the user before writing files.

## 3. Write clean, non-hacky scaffolds

- **`AGENTS.md`** (`< 100 lines`, `< 6 KB` at birth): four compact blocks — (1) 2–3 line repo identity + progressive-disclosure note, (2) scenario routing grouped by how work starts, (3) 5–7 real high-consequence invariants (never generic coding platitudes or linter duplicates), (4) directory map, verified commands, and known runtime gotchas.
- **`contexts/CONTEXT_MAP.md`**: placement rules (used by `/distill`), naming/dating convention, and a table registering existing durable docs (link existing `docs/` or ADRs rather than moving them unnecessarily).
- **`verify/README.md`**: lists real commands that actually run today (fast inner-loop checks vs. outer `gate` / `smoke`), approximate cost, what each proves, and **explicit blind spots** — never write a prose `VERIFY.md` or fake unimplemented commands.
- **`WORKFLOW.md` & `REVIEW.md`** *(only when selected in Step 2)*: strictly obey the boundary in `references/contracts.md` — routing/tiers/rounds in `WORKFLOW.md`; repo-calibrated `BLOCKER` floor, non-`BLOCKER` mute list, and diff-transition checks in `REVIEW.md`.

## 4. Verify before handing back

Before finishing:
1. Run `wc -l -c` on `AGENTS.md` to confirm it stays well under `< 120 lines` and `< 8 KB`.
2. Verify every relative path and every command listed in `AGENTS.md` and `verify/README.md` actually exists (run fast read-only checks where safe).
3. Report the created files, what was deliberately omitted (and when to add it later), and any open gaps the user needs to fill in (e.g., team-specific release gates). Do not commit or push.
