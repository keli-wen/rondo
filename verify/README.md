# Verification Harness (`verify/`)

Runnable checks for `keli-wen/rondo`. Every check runs locally with Python 3 and zero third-party packages.

## Check menu

| Tier | Command | Typical cost | What it proves |
|---|---|---|---|
| **Fast gate** (default) | `python3 verify/check.py` | `< 1s` | Valid & synchronized plugin/marketplace manifests (`version`, `description`, `keywords`); 1:1 directory & file parity between `skills/` and `skills-zh/`; valid YAML frontmatter (`name`, `description`, `metadata.short-description`); zero private-repo or local-path leaks; `AGENTS.md` stays within `< 120 lines` and `< 8 KB` (with intact `CLAUDE.md` symlink); zero broken relative links or asset references; valid XML in all `assets/*.svg`; acyclic skill dependency graph. |
| **Smoke check** | `python3 verify/check.py --smoke` | `~5–10s` (needs Chrome/Chromium) | Everything in Fast gate, plus headless Chrome layout stress checks (`scripts/check-report.py --stress`) on both `skills/long-horizon` and `skills-zh/long-horizon` report templates at `375px` and `1440px`. |

## Explicit blind spots

Passing `verify/check.py` does **not** prove:

1. **Semantic EN↔ZH translation quality**: parity checks verify matching paths and frontmatter, not that Chinese prose faithfully mirrors every nuanced constraint in English.
2. **Cross-skill prose contradictions**: static checks detect cycles in declared dependencies, not subtle policy drift between playbooks (audit these manually or with `/adlc-doctor deep`).
3. **Visual SVG aesthetics**: XML parsing proves valid SVG syntax, not legible spacing, contrast, or dark/light alignment — render modified SVGs with `rsvg-convert` and inspect the PNGs visually.
4. **Live model behavior**: prompt effectiveness and edge-case adherence require field tests or evals (e.g., Issue #2 for `/handoff`).
