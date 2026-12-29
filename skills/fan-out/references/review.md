# fan-out: review

Read this before dispatching a multi-agent code review — a high-risk diff, a milestone PR, or a subsystem audit (when the repo's `WORKFLOW.md` assigns a lightweight single-agent or author self-check tier, follow that tier instead of fanning out finders). Review fans out well when deep scrutiny is warranted because the axes are independent: each finder needs the same code, the repo's `REVIEW.md` (if present, so project-specific domain priors, mute lists, and blocker thresholds apply upfront), and one focused question.

**Split by dimension, one finder per axis.** The four defaults:

- **correctness** — does the code do what it claims: logic, edge cases, error and retry paths, concurrency, resource lifetimes, and tests that only appear to test something
- **standards** — does it follow *this* repo's conventions, both documented (lint and formatter config, CONTRIBUTING, CLAUDE.md / AGENTS.md, ADRs) and observed (how the neighbouring modules already do it). Tell the finder to establish the convention from the repo before judging anything, and to cite the file that establishes it — a convention it cannot cite is a preference, not a finding.
- **spec alignment** — does it do what the originating issue, ticket, or spec actually asked: requirements left unmet, cases silently dropped, and scope the author added on their own
- **security** — untrusted input reaching a sink, authz checks missing or done in the wrong layer, secrets and logging, injection, unsafe defaults

The standards and spec-alignment axes are adapted from `code-review` in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT).

Add axes when the change earns them — performance, migration and backward compatibility, public API surface, operability. Drop an axis only when the diff plainly has none of that surface, and say in the report that you dropped it.

**Give every finder the same code and a different question.** Inputs by reference: base ref, changed paths, the originating issue. Each returns findings as items, never prose: location as `file:line`, what is wrong, why it is wrong here, proposed severity, and the evidence — the quoted code, the cited convention, the requirement it misses. Forbid cross-axis commentary; a finder cannot see the other finders and should not guess at them.

**Then falsify candidate blockers adversarially (right-sized, never 1-agent-per-nit).** Reviewers reliably produce claims that sound plausible and are wrong. Pass candidate blocking/should-fix findings and the surrounding code — without the finders' confidence, author self-assessment, or persuasive reasoning — to a fresh adversarial falsification pass (split into parallel verifiers only across genuinely distinct subsystems on a large audit; skip `FYI`/nits). Its job is to kill weak findings by checking obvious refutations: the guard exists upstream, the branch is unreachable, `REVIEW.md` mutes that class of complaint, or the requirement is met elsewhere. Keep confirmed findings; drop refuted ones. **Never silently drop a serious risk (such as missing authorization or data-loss exposure) merely because it was not executed live** — instead scale the claim honestly to what the evidence proves and flag the unverified risk explicitly.

**Integrate into one severity-ranked report.** Merge duplicates across axes into a single entry that names every axis that found it — an issue three finders hit independently is usually the most important one on the list. Rank blocking, then should-fix, then nits, and keep nits short. One entry per real problem, written by you. Never pass agent outputs through as a stack.

**State coverage.** What was reviewed (refs, paths, file count), and what was not: generated files, vendored dependencies, an axis you dropped and why, anything too large to read in full. No silent truncation — an unstated gap reads as a clean bill of health.
