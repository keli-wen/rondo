# Verification Harness (`verify/`)

Runnable checks for `keli-wen/rondo`. Every check runs locally with Python 3 and zero third-party packages.

## Check menu

| Tier | Command | Typical cost | What it proves |
|---|---|---|---|
| **Fast gate** (default) | `python3 verify/check.py` | `< 1s` | Valid & synchronized plugin/marketplace manifests (`version`, `description`, `keywords`); 1:1 directory & file parity between `skills/` and `skills-zh/`; valid YAML frontmatter (`name`, `description`, `metadata.short-description`); every non-`handback` skill in `skills/` and `skills-zh/` synced verbatim with `contexts/shared-output-principle.md`; zero private-repo or local-path leaks; `AGENTS.md` stays within `< 120 lines` and `< 8 KB` (with intact `CLAUDE.md` symlink); zero broken relative links or asset references; valid XML in all `assets/*.svg`; acyclic downward-only skill dependency graph; clean AGY `rondo-*` plugin bundle packaging with zero unprefixed sibling refs. |

## Explicit blind spots

Passing `verify/check.py` does **not** prove:

1. **Semantic EN↔ZH translation quality**: parity checks verify matching paths and frontmatter, not that Chinese prose faithfully mirrors every nuanced constraint in English.
2. **Cross-skill prose contradictions**: static checks detect cycles in declared dependencies, not subtle policy drift between playbooks (audit these manually or with `/adlc-doctor deep`).
3. **Visual SVG aesthetics**: XML parsing proves valid SVG syntax, not legible spacing, contrast, or dark/light alignment — render modified SVGs and inspect visually.
4. **Live model behavior**: prompt effectiveness (e.g., `/just-ask` not mutating files, `/fan-out` Explore mode not leaking layout priors, `/grill-me` stopping at zero questions when direction is settled) requires behavioral evals across target harnesses.
