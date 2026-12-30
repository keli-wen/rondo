#!/usr/bin/env python3
"""Deterministic verification suite for keli-wen/rondo.

Usage:
    python3 verify/check.py          # Fast mechanical gate (< 1s)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_MANIFESTS = [
    ROOT / ".claude-plugin/plugin.json",
    ROOT / ".claude-plugin/marketplace.json",
    ROOT / ".codex-plugin/plugin.json",
    ROOT / ".agents/plugins/marketplace.json",
]

AGENTS_MAX_LINES = 120
AGENTS_MAX_BYTES = 8192

# Guard against accidental leaks of private/local paths or internal-only tooling.
LEAK_PATTERNS = [
    (re.compile(r"/Users/[A-Za-z0-9._-]+/"), "local macOS home path"),
    (re.compile(r"/home/[A-Za-z0-9._-]+/"), "local Linux home path"),
    (re.compile(r"\.cospan/"), "private .cospan path"),
    (re.compile(r"\binterview-coder\b"), "private project name"),
]

# Public skill inventory and allowed downward-only dependencies.
SKILL_LAYERS = {
    "rondo": 0,
    "adlc-doctor": 1,
    "arch-doctor": 1,
    "automation": 1,
    "distill": 1,
    "grill-me": 1,
    "zoom-out": 1,
    "prototype": 2,
    "fan-out": 3,
    "handoff": 4,
    "handback": 5,
    "just-ask": None,  # one-shot read-only
    "teach": None,     # read-only explanation
}


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.passed: list[str] = []

    def ok(self, msg: str) -> None:
        self.passed.append(msg)
        print(f"PASS  {msg}")

    def fail(self, msg: str) -> None:
        self.errors.append(msg)
        print(f"FAIL  {msg}")


def real_skill_dirs(base: Path) -> dict[str, Path]:
    """Return non-symlink skill directories under skills/ or skills-zh/."""
    out: dict[str, Path] = {}
    if not base.is_dir():
        return out
    for entry in sorted(base.iterdir()):
        if entry.name.startswith(".") or entry.is_symlink():
            continue
        if entry.is_dir():
            out[entry.name] = entry
    return out


def relative_tree(skill_dir: Path) -> list[str]:
    files: list[str] = []
    for path in sorted(skill_dir.rglob("*")):
        if "__pycache__" in path.parts or path.name.startswith("."):
            continue
        if path.is_file():
            files.append(path.relative_to(skill_dir).as_posix())
    return files


def parse_frontmatter(path: Path) -> dict[str, str] | None:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    block = text[4:end]
    fields: dict[str, str] = {}
    in_metadata = False
    for raw in block.splitlines():
        if not raw.strip():
            continue
        if raw.startswith("metadata:"):
            in_metadata = True
            continue
        if in_metadata and raw.startswith("  "):
            if ":" in raw:
                k, v = raw.strip().split(":", 1)
                fields[f"metadata.{k.strip()}"] = v.strip().strip('"').strip("'")
            continue
        in_metadata = False
        if ":" in raw:
            k, v = raw.split(":", 1)
            fields[k.strip()] = v.strip().strip('"').strip("'")
    return fields


def check_manifests(rep: Reporter) -> None:
    parsed: dict[Path, dict] = {}
    for path in EXPECTED_MANIFESTS:
        if not path.is_file():
            rep.fail(f"missing manifest: {path.relative_to(ROOT)}")
            continue
        try:
            parsed[path] = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            rep.fail(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")

    if len(parsed) != len(EXPECTED_MANIFESTS):
        return

    claude_p = parsed[ROOT / ".claude-plugin/plugin.json"]
    claude_m = parsed[ROOT / ".claude-plugin/marketplace.json"]
    codex_p = parsed[ROOT / ".codex-plugin/plugin.json"]
    agents_m = parsed[ROOT / ".agents/plugins/marketplace.json"]

    versions = {
        ".claude-plugin/plugin.json": claude_p.get("version"),
        ".codex-plugin/plugin.json": codex_p.get("version"),
    }
    if len(set(versions.values())) != 1 or not claude_p.get("version"):
        rep.fail(f"manifest version mismatch: {versions}")

    descriptions = {
        ".claude-plugin/plugin.json": claude_p.get("description"),
        ".claude-plugin/marketplace.json": claude_m.get("description"),
        ".claude-plugin/marketplace.json[plugins.0]": (claude_m.get("plugins") or [{}])[0].get("description"),
        ".codex-plugin/plugin.json": codex_p.get("description"),
        ".codex-plugin/plugin.json[interface.longDescription]": (codex_p.get("interface") or {}).get("longDescription"),
    }
    if len(set(descriptions.values())) != 1 or not claude_p.get("description"):
        rep.fail(f"manifest description mismatch: {descriptions}")

    kw_sets = {
        ".claude-plugin/plugin.json": claude_p.get("keywords"),
        ".claude-plugin/marketplace.json[plugins.0.tags]": (claude_m.get("plugins") or [{}])[0].get("tags"),
        ".codex-plugin/plugin.json": codex_p.get("keywords"),
    }
    if len({tuple(v or []) for v in kw_sets.values()}) != 1 or not claude_p.get("keywords"):
        rep.fail(f"manifest keywords/tags mismatch: {kw_sets}")

    if agents_m.get("name") != "rondo" or not agents_m.get("plugins"):
        rep.fail(".agents/plugins/marketplace.json missing rondo plugin entry")

    if not any("manifest" in e or "JSON" in e for e in rep.errors):
        rep.ok(f"manifests synchronized (v{claude_p['version']}, 4 files)")


def check_skills_parity_and_frontmatter(rep: Reporter) -> None:
    en = real_skill_dirs(ROOT / "skills")
    zh = real_skill_dirs(ROOT / "skills-zh")

    if not en:
        rep.fail("no real skill directories found under skills/")
        return

    en_names, zh_names = set(en), set(zh)
    if en_names != zh_names:
        only_en = sorted(en_names - zh_names)
        only_zh = sorted(zh_names - en_names)
        rep.fail(f"skills/ vs skills-zh/ directory mismatch: only_en={only_en}, only_zh={only_zh}")

    before_errors = len(rep.errors)
    for name in sorted(en_names & zh_names):
        en_tree = relative_tree(en[name])
        zh_tree = relative_tree(zh[name])
        if en_tree != zh_tree:
            rep.fail(f"file parity mismatch for skill '{name}': en={en_tree} vs zh={zh_tree}")

        for pack, base_dir in (("skills", en[name]), ("skills-zh", zh[name])):
            skill_md = base_dir / "SKILL.md"
            if not skill_md.is_file():
                rep.fail(f"missing {pack}/{name}/SKILL.md")
                continue
            fm = parse_frontmatter(skill_md)
            if not fm:
                rep.fail(f"invalid or missing YAML frontmatter in {pack}/{name}/SKILL.md")
                continue
            if fm.get("name") != name:
                rep.fail(f"{pack}/{name}/SKILL.md frontmatter name='{fm.get('name')}' != '{name}'")
            if not fm.get("description"):
                rep.fail(f"{pack}/{name}/SKILL.md missing description")
            if not fm.get("metadata.short-description"):
                rep.fail(f"{pack}/{name}/SKILL.md missing metadata.short-description")

    if len(rep.errors) == before_errors:
        rep.ok(f"skills/ ↔ skills-zh/ parity & frontmatter valid ({len(en_names)} skills)")


def check_shared_output_sync(rep: Reporter) -> None:
    script = ROOT / "scripts/sync-shared-output.py"
    if not script.is_file():
        rep.fail("missing scripts/sync-shared-output.py")
        return
    proc = subprocess.run(
        [sys.executable, "-I", str(script), "--check"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        rep.fail(f"shared output principle out of sync:\n{(proc.stdout + proc.stderr).strip()}")
    else:
        rep.ok("shared output principle synced across all EN & ZH skills")


def check_agents_budget(rep: Reporter) -> None:
    agents = ROOT / "AGENTS.md"
    if not agents.is_file():
        rep.fail("missing root AGENTS.md")
        return

    raw = agents.read_bytes()
    lines = raw.decode("utf-8").splitlines()
    if len(lines) > AGENTS_MAX_LINES:
        rep.fail(f"AGENTS.md exceeds line budget: {len(lines)} > {AGENTS_MAX_LINES}")
    if len(raw) > AGENTS_MAX_BYTES:
        rep.fail(f"AGENTS.md exceeds byte budget: {len(raw)} > {AGENTS_MAX_BYTES}")

    claude = ROOT / "CLAUDE.md"
    if claude.exists() or claude.is_symlink():
        if not claude.is_symlink() or os.readlink(claude) != "AGENTS.md":
            rep.fail("CLAUDE.md exists but is not a symlink to AGENTS.md")

    if not any("AGENTS.md" in e or "CLAUDE.md" in e for e in rep.errors):
        rep.ok(f"AGENTS.md within budget ({len(lines)} lines, {len(raw)} bytes) + CLAUDE.md symlink intact")


def collect_markdown_files() -> list[Path]:
    files: list[Path] = []
    for name in ("README.md", "README.zh-CN.md", "INSTALL.md", "INSTALL.zh-CN.md", "AGENTS.md"):
        p = ROOT / name
        if p.is_file():
            files.append(p)
    for folder in ("contexts", "verify", ".github"):
        d = ROOT / folder
        if d.is_dir():
            files.extend(sorted(d.rglob("*.md")))
    for pack in ("skills", "skills-zh"):
        for skill_dir in real_skill_dirs(ROOT / pack).values():
            files.extend(sorted(skill_dir.rglob("*.md")))
    return files


def check_links_and_leaks(rep: Reporter) -> None:
    md_link_re = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
    html_attr_re = re.compile(r'(?:src|srcset|href)="([^"]+)"')

    md_files = collect_markdown_files()
    before_errors = len(rep.errors)

    for path in md_files:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()

        # Leak scan (skip contexts docs discussing the rule and AGENTS.md).
        if not rel.startswith("contexts/") and rel != "AGENTS.md":
            for pattern, label in LEAK_PATTERNS:
                for match in pattern.finditer(text):
                    line_no = text.count("\n", 0, match.start()) + 1
                    rep.fail(f"leak ({label}) in {rel}:{line_no}: {match.group(0)}")

        # Strip fenced code blocks before checking links.
        stripped = re.sub(r"```.*?```", "", text, flags=re.S)
        targets = md_link_re.findall(stripped) + html_attr_re.findall(stripped)
        for raw_target in targets:
            target = raw_target.strip()
            if (
                not target
                or target.startswith(("http://", "https://", "mailto:", "#"))
                or target.startswith("<")
            ):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                rep.fail(f"broken relative link in {rel}: {target}")

    if len(rep.errors) == before_errors:
        rep.ok(f"relative links & anti-leak scan clean ({len(md_files)} markdown files)")


def check_svgs(rep: Reporter) -> None:
    assets_dir = ROOT / "assets"
    svgs = sorted(assets_dir.glob("*.svg"))
    if not svgs:
        rep.fail("no SVG files found under assets/")
        return

    before_errors = len(rep.errors)
    for svg in svgs:
        try:
            ET.parse(svg)
        except ET.ParseError as exc:
            rep.fail(f"invalid SVG XML in {svg.relative_to(ROOT)}: {exc}")

    if len(rep.errors) == before_errors:
        rep.ok(f"all SVG assets parse cleanly ({len(svgs)} files)")


def check_dag(rep: Reporter) -> None:
    en = real_skill_dirs(ROOT / "skills")
    slash_re = re.compile(r"`/([a-z][a-z0-9-]+)`")
    before_errors = len(rep.errors)

    for name in sorted(SKILL_LAYERS.keys() - en.keys()):
        rep.fail(f"registered skill missing from skills/: {name}")

    # The entry point declares its dependencies in the routing table itself.
    expected = set(SKILL_LAYERS) - {"rondo"}
    for pack in ("skills", "skills-zh"):
        entry = ROOT / pack / "rondo" / "SKILL.md"
        if entry.is_file():
            routes = {
                ref for row in entry.read_text(encoding="utf-8").splitlines()
                if row.startswith("|") for ref in slash_re.findall(row)
            }
            if routes != expected:
                rep.fail(f"{pack}/rondo routes: missing={sorted(expected - routes)}, unexpected={sorted(routes - expected)}")

    for name, skill_dir in en.items():
        if name not in SKILL_LAYERS:
            rep.fail(f"skill '{name}' missing from SKILL_LAYERS in verify/check.py")
            continue
        layer = SKILL_LAYERS[name]
        if layer is None:
            continue
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue  # Already reported by the parity check.
        for line in skill_md.read_text(encoding="utf-8").splitlines():
            if "dependency direction" not in line.lower():
                continue
            for ref in slash_re.findall(line):
                if ref not in SKILL_LAYERS:
                    rep.fail(f"skills/{name}/SKILL.md references unknown skill '/{ref}'")
                    continue
                target_layer = SKILL_LAYERS[ref]
                if target_layer is not None and target_layer <= layer:
                    rep.fail(
                        f"DAG layer violation: '{name}' (L{layer}) depends on '{ref}' (L{target_layer})"
                    )

    if len(rep.errors) == before_errors:
        rep.ok("registered skills present and dependency layers acyclic (downward-only)")


def check_agy_packaging(rep: Reporter) -> None:
    script = ROOT / "scripts/build-agy-plugin.py"
    if not script.is_file():
        rep.fail("missing scripts/build-agy-plugin.py")
        return

    en_names = sorted(real_skill_dirs(ROOT / "skills"))
    claude_p = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    unprefixed_re = re.compile(
        r"(?<![A-Za-z0-9_./-])([/$])("
        + "|".join(re.escape(n) for n in sorted(en_names, key=len, reverse=True))
        + r")(?![A-Za-z0-9_/-]|\.[A-Za-z0-9_])"
    )

    before_errors = len(rep.errors)
    with tempfile.TemporaryDirectory(prefix="rondo-agy-check-") as tmp:
        out = Path(tmp) / "rondo"
        proc = subprocess.run(
            [sys.executable, "-I", str(script), "--output", str(out)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            rep.fail(f"build-agy-plugin.py failed:\n{(proc.stdout + proc.stderr).strip()}")
            return

        manifest_path = out / "plugin.json"
        if not manifest_path.is_file():
            rep.fail("AGY bundle missing plugin.json")
            return
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("version") != claude_p.get("version") or manifest.get("description") != claude_p.get("description"):
            rep.fail("AGY bundle plugin.json out of sync with .claude-plugin/plugin.json")
        if manifest.get("logo") and not (out / manifest["logo"]).is_file():
            rep.fail(f"AGY bundle missing logo asset: {manifest['logo']}")

        built_dirs = real_skill_dirs(out / "skills")
        expected = {f"rondo-{n}" for n in en_names}
        if set(built_dirs) != expected:
            rep.fail(f"AGY bundle skills mismatch: got={sorted(built_dirs)}, expected={sorted(expected)}")
        else:
            for prefixed, skill_dir in built_dirs.items():
                fm = parse_frontmatter(skill_dir / "SKILL.md")
                if not fm or fm.get("name") != prefixed:
                    rep.fail(f"AGY bundle {prefixed}/SKILL.md frontmatter name mismatch: {fm}")
                for md in sorted(skill_dir.rglob("*.md")):
                    m = unprefixed_re.search(md.read_text(encoding="utf-8"))
                    if m:
                        rep.fail(
                            f"AGY bundle {md.relative_to(out)} still contains unprefixed ref '{m.group(0)}'"
                        )

    if len(rep.errors) == before_errors:
        rep.ok(f"AGY plugin packaging clean ({len(en_names)} rondo-* skills)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify keli-wen/rondo invariants.")
    parser.add_argument("--smoke", action="store_true", help="Reserved flag (all checks run in fast gate).")
    parser.parse_args()

    rep = Reporter()
    check_manifests(rep)
    check_skills_parity_and_frontmatter(rep)
    check_shared_output_sync(rep)
    check_agents_budget(rep)
    check_links_and_leaks(rep)
    check_svgs(rep)
    check_dag(rep)
    check_agy_packaging(rep)

    print("-" * 52)
    print(f"Summary: {len(rep.passed)} passed, {len(rep.errors)} failed")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
