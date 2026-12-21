#!/usr/bin/env python3
"""Build or install the Antigravity (AGY) plugin bundle for keli-wen/rondo.

Antigravity loads plugin skills into a flat skill namespace keyed by each
SKILL.md's frontmatter `name`. To avoid name collisions and keep all Rondo
skills grouped together in AGY without duplicating source files or causing
`/rondo:rondo-*` stuttering in Claude Code / Codex, this script generates a
clean AGY plugin bundle with a configurable skill prefix (default: `rondo-`),
rewriting directory names, frontmatter `name`, headings, and internal sibling
`/skill` / `$skill` references.

Usage:
    python3 scripts/build-agy-plugin.py
    python3 scripts/build-agy-plugin.py --output /tmp/rondo-agy
    python3 scripts/build-agy-plugin.py --lang zh --prefix rondo-
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = Path.home() / ".gemini" / "config" / "plugins" / "rondo"
DEFAULT_PREFIX = "rondo-"


def real_skill_dirs(base: Path) -> list[Path]:
    """Return sorted non-symlink skill directories under skills/ or skills-zh/."""
    if not base.is_dir():
        raise FileNotFoundError(f"Missing skills directory: {base}")
    return [
        entry
        for entry in sorted(base.iterdir())
        if entry.is_dir() and not entry.is_symlink() and not entry.name.startswith(".")
    ]


def build_ref_pattern(skill_names: list[str]) -> re.Pattern[str]:
    # Match `/skill` or `$skill` invocations while ignoring paths (`skills/foo/`,
    # `.long-horizon/`, `../to-ctx`) and longer hyphenated identifiers.
    ordered = sorted(skill_names, key=len, reverse=True)
    joined = "|".join(re.escape(name) for name in ordered)
    return re.compile(rf"(?<![A-Za-z0-9_./-])([/$])({joined})(?![A-Za-z0-9_./-])")


def rewrite_markdown(
    text: str,
    skill_name: str,
    prefix: str,
    ref_pattern: re.Pattern[str],
    is_skill_md: bool,
) -> str:
    prefixed = f"{prefix}{skill_name}"

    if is_skill_md and text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            fm = text[4:end]
            body = text[end + 5 :]
            fm = re.sub(
                rf"(?m)^name:\s*{re.escape(skill_name)}\s*$",
                f"name: {prefixed}",
                fm,
                count=1,
            )
            fm = ref_pattern.sub(lambda m: f"{m.group(1)}{prefix}{m.group(2)}", fm)
            body = re.sub(
                rf"(?m)^#\s+{re.escape(skill_name)}(?=$|[:：\s])",
                f"# {prefixed}",
                body,
                count=1,
            )
            body = ref_pattern.sub(lambda m: f"{m.group(1)}{prefix}{m.group(2)}", body)
            return f"---\n{fm}\n---\n{body}"

    out = re.sub(
        rf"(?m)^#\s+{re.escape(skill_name)}(?=$|[:：\s])",
        f"# {prefixed}",
        text,
        count=1,
    )
    return ref_pattern.sub(lambda m: f"{m.group(1)}{prefix}{m.group(2)}", out)


def build_plugin_manifest(prefix: str) -> dict:
    claude_manifest = json.loads(
        (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
    )
    return {
        "name": claude_manifest["name"],
        "displayName": claude_manifest.get("displayName", "Rondo"),
        "version": claude_manifest["version"],
        "description": claude_manifest["description"],
        "logo": "assets/logo.svg",
        "author": claude_manifest["author"],
        "homepage": claude_manifest["homepage"],
        "repository": claude_manifest["repository"],
        "suggestedPrompts": [
            f"Run /{prefix}adlc-doctor to diagnose this repository's ADLC setup and propose proportional scaffolds.",
            f"Run /{prefix}to-adlc on these audit findings to elevate them into ADLC upgrades and high-level Issues.",
            f"Use /{prefix}ctx-grill to stress-test this plan and file resolved decisions back with /{prefix}to-ctx.",
        ],
    }


def copy_skill_dir(
    src_dir: Path,
    dst_dir: Path,
    skill_name: str,
    prefix: str,
    ref_pattern: re.Pattern[str],
) -> None:
    dst_dir.mkdir(parents=True, exist_ok=True)
    for src_path in sorted(src_dir.rglob("*")):
        if "__pycache__" in src_path.parts or src_path.name.startswith("."):
            continue
        rel = src_path.relative_to(src_dir)
        dst_path = dst_dir / rel
        if src_path.is_dir():
            dst_path.mkdir(parents=True, exist_ok=True)
            continue
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        if src_path.suffix == ".md":
            rewritten = rewrite_markdown(
                src_path.read_text(encoding="utf-8"),
                skill_name=skill_name,
                prefix=prefix,
                ref_pattern=ref_pattern,
                is_skill_md=(rel.as_posix() == "SKILL.md"),
            )
            dst_path.write_text(rewritten, encoding="utf-8")
        else:
            shutil.copy2(src_path, dst_path)


def build_agy_plugin(output_dir: Path, prefix: str = DEFAULT_PREFIX, lang: str = "en") -> list[str]:
    source_root = ROOT / ("skills-zh" if lang == "zh" else "skills")
    skill_dirs = real_skill_dirs(source_root)
    if not skill_dirs:
        raise RuntimeError(f"No skill directories found in {source_root}")

    skill_names = [d.name for d in skill_dirs]
    ref_pattern = build_ref_pattern(skill_names)
    manifest = build_plugin_manifest(prefix)

    output_dir = output_dir.expanduser().resolve()
    output_dir.parent.mkdir(parents=True, exist_ok=True)

    # Stage into a sibling temp dir before replacing output_dir so partial writes
    # never corrupt an active plugin installation.
    with tempfile.TemporaryDirectory(dir=output_dir.parent, prefix=".rondo-agy-stage-") as tmp:
        stage = Path(tmp) / "bundle"
        stage.mkdir()

        (stage / "plugin.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

        logo_src = ROOT / "assets" / "logo.svg"
        if logo_src.is_file():
            (stage / "assets").mkdir()
            shutil.copy2(logo_src, stage / "assets" / "logo.svg")

        license_src = ROOT / "LICENSE"
        if license_src.is_file():
            shutil.copy2(license_src, stage / "LICENSE")

        skills_out = stage / "skills"
        skills_out.mkdir()
        built_names: list[str] = []
        for skill_dir in skill_dirs:
            prefixed = f"{prefix}{skill_dir.name}"
            copy_skill_dir(
                src_dir=skill_dir,
                dst_dir=skills_out / prefixed,
                skill_name=skill_dir.name,
                prefix=prefix,
                ref_pattern=ref_pattern,
            )
            built_names.append(prefixed)

        if output_dir.exists() or output_dir.is_symlink():
            if output_dir.is_symlink() or output_dir.is_file():
                output_dir.unlink()
            else:
                shutil.rmtree(output_dir)
        shutil.move(str(stage), str(output_dir))

    return built_names


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build or install the Antigravity (AGY) plugin bundle with rondo- prefixed skills."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"Target plugin directory (default: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--prefix",
        default=DEFAULT_PREFIX,
        help=f"Skill name prefix (default: {DEFAULT_PREFIX!r})",
    )
    parser.add_argument(
        "--lang",
        choices=("en", "zh"),
        default="en",
        help="Skill language pack to bundle (default: en)",
    )
    args = parser.parse_args()

    built = build_agy_plugin(output_dir=args.output, prefix=args.prefix, lang=args.lang)
    print(f"Built AGY plugin at {args.output.expanduser().resolve()} ({len(built)} skills):")
    for name in built:
        print(f"  - {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
