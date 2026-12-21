---
name: to-adlc
description: Investigate bugs, scan findings, audit reports, or PR review comments to determine whether they reveal recurring problems in system design or repository context. Verify claims, filter noise, and propose high-level refactoring Issues only when warranted.
metadata:
  short-description: Assess whether findings warrant refactoring
---

# to-adlc

A reported bug may be an isolated mistake or one instance of a wider problem. `/to-adlc` investigates how far the problem extends and whether its root cause warrants refactoring. **Completing the investigation with zero proposals is a successful outcome.**

This skill complements the other setup skills in Rondo. `/adlc-doctor` establishes and cleans up the repository's instruction and contract layer, `/arch-doctor` handles module layout and import boundaries, and `/to-ctx` files individual settled conclusions into durable documentation. `/to-adlc` examines system design and context recall before deciding whether to propose an Issue.

**Language**: write chat replies and Issue proposals in the user's language. When editing repository files, match the language already used in that repository.

## Workflow

### 1. Check whether the repository already has an ADLC foundation

Before analyzing the findings, inspect whether the repository already has a maintained agentic development foundation and context system, such as root entry instructions (`AGENTS.md` or `CLAUDE.md`), a structured `contexts/` directory, and clear workflow or review contracts.

If the repository does not have this foundation yet, stop here and recommend running `/adlc-doctor` first to build the baseline setup and context layer. Trying to elevate defects on top of an unconfigured repository usually produces scattered rules and fragile local fixes. Once the repository has a working context structure, return to `/to-adlc` to fold the findings into it.

### 2. Verify claims, filter noise, and expand outward to check how widespread the problem is

Do not treat the initial list of bugs or audit findings as either complete or fully accurate. First, spot-check representative high-impact claims directly in the cited source files (including callers, shared utilities, backend handlers, and localization or configuration files) to weed out false positives and misread call paths.

Second, do not stop at the specific locations mentioned in the input. A bug that appears in one page, endpoint, or handler often hides a broader family of defects elsewhere in the repository. Look for sibling modules, parallel workflows, and adjacent layers where the same assumption, duplication, or hardcoding may have been repeated. If the codebase is large or the suspected blast radius spans multiple modules, ask the user before spawning targeted read-only sub-agents (using `/fan-out` research patterns when appropriate) to gather broader evidence across the repository and determine whether a symptom is truly isolated or widespread.

Once verification and expansion are complete, separate every finding into three groups:

- **Widespread or recurring system problems**: verified defects, design flaws, duplications, or contract mismatches that span multiple surfaces or will naturally reappear as the codebase scales. These move to Step 3.
- **Isolated one-off bugs**: real mistakes confirmed to be local to a single spot with no wider design or context gap behind them. Mention local fixes briefly when useful.
- **Noise and over-claims**: false positives, aesthetic preferences, or low-impact micro-inconsistencies that do not warrant dedicated Issues. Explain exclusions when the reason would help the user.

If verification and expansion reveal no systemic problem, stop here and skip Steps 3 and 4. If there is nothing useful to report, no output is required.

### 3. Diagnose both foundational design flaws and context system failures

Avoid grouping problems by page, directory, or raw severity tag. Read the affected code together with the repository's existing context documents, and diagnose each recurring class of problem along two equal dimensions:

1. **Foundational code and system design**: Ask whether the design itself was flawed from the start, rather than assuming the issue is only documentation. Watch closely for three patterns that do not scale well as the system grows:
   - **Non-general hardcoding**: encoding specific platforms, locales, limits, roles, or special-case branches directly into business logic instead of designing a general, extensible mechanism driven by explicit data or contracts. Hardcoded special cases accumulate rapidly and contradict scalable, general design principles.
   - **Structural duplication**: maintaining multiple parallel implementations of the same workflow, component, formatter, or state machine across features, so improvements and fixes applied to one copy never reach the others.
   - **Forgiving or leaky boundaries**: silent fallback defaults (such as silently defaulting a missing platform or region), untyped cross-layer strings, or layout and state boundaries that force every consumer to remember hidden caveats.
2. **Existing context system and recall**: Alongside design, examine the repository's context layer:
   - Does the intended design principle or boundary actually exist in the repository's context system yet, or did the area evolve without a settled contract?
   - If the rule or design already exists, why did agents fail to recall or follow it when modifying these files? Check for outdated examples in design or architecture documents that still recommend retired components, guidance fragmented across multiple files with no clear path from the entry point, or stale copies in the codebase whose local patterns override distant documentation.
   - What redundancies in existing context documents and legacy code are currently adding noise and distorting future decisions?

### 4. Propose bold refactoring where the diagnosis warrants it

With coding agents, refactoring is inexpensive and compounds across every future session. This applies to foundational code design, and it applies equally to the repository's context system. When early design choices have turned into widespread hardcoding and duplication, or when context documents have become stale and overlapping, prefer bold refactoring (replacing hardcoded branches with general designs, collapsing duplicate implementations, merging and rewriting outdated context, and deleting obsolete conventions) rather than adding another layer of patches on top.

When deciding how to resolve each root cause, follow three principles:

- **Refactor the underlying design and code cleanly**: Replace ad-hoc hardcoding with general, explicit contracts (such as required parameters, shared types and schemas, capability registries, and single canonical components or layouts) so the right pattern carries itself in code. Delete dead code, unreachable legacy branches, and parallel clones so only one clean reference implementation remains. Preserve backward-compatible readers wherever persisted historical data still depends on them.
- **Refactor and enrich the context system boldly**: Consolidate scattered or conflicting guidance into one clear owner, update or remove outdated examples so documents match the live codebase, and capture newly settled general design principles cleanly in durable context (using `/to-ctx` when filing or reorganizing docs) so future sessions can recall them directly from the repository's entry routing. Avoid trying to solve recall gaps by packing more prose into always-on files like `AGENTS.md`.
- **Stay conservative with script-based verification and micro-tests**: Avoid adding regex or text-pattern linters whenever possible. Surface pattern checks on source text are easy to bypass or reward-hack, tend to produce false positives, and age poorly as models improve. For similar reasons, avoid piling up narrow mock unit tests to patch over surface symptoms, since passing an isolated mock rarely stops the same mistake from appearing in neighboring modules. Reserve automated checks for clear structural or cross-boundary contracts that a compiler, parser, or genuine behavioral check can verify reliably, and never invent a script simply to make an Issue look systematic.

## Output and boundaries

- **No minimum output**: Never invent findings, abstractions, or context rules to fill a report. Omit empty sections.
- **Read-only by default**: On the first pass, do not edit repository files or create external Issues. If refactoring is warranted, describe each proposed Issue in plain language without internal tier codes or private jargon. Explain the verified pattern, its root cause in design or context or both, the proposed changes, and which findings they resolve. Flag any product-scope decisions that need user confirmation.
- **Confirm before taking action**: Ask the user before spawning expensive or broad sub-agent investigations when scope is unclear, and always wait for user confirmation before filing Issues in a tracker, applying refactoring changes to the repository, or running git commits and pushes.
- **Dependency direction**: may use `/fan-out` (for parallel claim verification, sibling-surface expansion, or independent refactoring waves) and `/to-ctx` (for filing or reorganizing durable context); never invokes user-facing mode skills.
