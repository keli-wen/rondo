#!/usr/bin/env python3
"""Sync or verify the Shared Output Principle block across all Rondo skills.

Every skill in `skills/` and `skills-zh/` (except `handback`, which owns the
full human-attention protocol) carries the canonical human-facing output block
from `contexts/shared-output-principle.md` between explicit marker comments so
even standalone single-skill installs inherit the standard with zero runtime
cross-skill dependency.

Usage:
    python3 scripts/sync-shared-output.py          # Update skills in place
    python3 scripts/sync-shared-output.py --check  # Fail non-zero if out of sync
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "contexts" / "shared-output-principle.md"
EXEMPT = {"handback"}

SYNC_START = "<!-- shared-output:start -->"
SYNC_END = "<!-- shared-output:end -->"


def extract_canonical(lang: str) -> str:
    text = SOURCE.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"<!-- shared-output:{lang}:start -->\n(.*?)\n<!-- shared-output:{lang}:end -->",
        re.S,
    )
    match = pattern.search(text)
    if not match:
        raise RuntimeError(f"Missing canonical {lang} block in {SOURCE}")
    return match.group(1).strip()


def expected_section(lang: str) -> str:
    return f"{SYNC_START}\n{extract_canonical(lang)}\n{SYNC_END}"


def real_skill_dirs(base: Path) -> list[Path]:
    return [
        entry
        for entry in sorted(base.iterdir())
        if entry.is_dir() and not entry.is_symlink() and not entry.name.startswith(".")
    ]


def sync_or_check(check_only: bool) -> int:
    drifted: list[str] = []
    marker_re = re.compile(
        rf"{re.escape(SYNC_START)}.*?{re.escape(SYNC_END)}",
        re.S,
    )

    for pack, lang in (("skills", "en"), ("skills-zh", "zh")):
        target_block = expected_section(lang)
        for skill_dir in real_skill_dirs(ROOT / pack):
            if skill_dir.name in EXEMPT:
                continue
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.is_file():
                continue
            original = skill_md.read_text(encoding="utf-8")
            if marker_re.search(original):
                updated = marker_re.sub(lambda _: target_block, original, count=1)
            else:
                updated = original.rstrip() + "\n\n" + target_block + "\n"

            if updated != original:
                rel = skill_md.relative_to(ROOT).as_posix()
                drifted.append(rel)
                if not check_only:
                    skill_md.write_text(updated, encoding="utf-8")

    if check_only:
        if drifted:
            for rel in drifted:
                print(f"OUT OF SYNC: {rel}")
            return 1
        print("OK: all skills synced with contexts/shared-output-principle.md")
        return 0

    if drifted:
        print(f"Synced {len(drifted)} skill files:")
        for rel in drifted:
            print(f"  - {rel}")
    else:
        print("Already in sync.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync shared output principle into Rondo skills.")
    parser.add_argument("--check", action="store_true", help="Check only; exit 1 if any skill is out of sync.")
    args = parser.parse_args()
    return sync_or_check(check_only=args.check)


if __name__ == "__main__":
    raise SystemExit(main())
