#!/usr/bin/env python3
"""Cross-harness installer for CellWiki skills (Claude, Codex, DeepSeek Harness, Antigravity)."""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

SKILLS = ("cellwiki-query", "cellwiki-kb", "cellwiki-ingest", "cellwiki-audit")
ROOT = Path(__file__).resolve().parent


def target_dirs(target: str, project: Path | None) -> list[Path]:
    base = project.resolve() if project else Path.home()
    mapping = {
        "shared": [base / ".agents" / "skills"],
        "codex": [base / ".agents" / "skills"],
        "antigravity": [base / ".agents" / "skills"],
        "claude": [base / ".claude" / "skills"],
        "dsh": [base / ".dsh" / "skills"],
    }
    if target == "all":
        seen: list[Path] = []
        for paths in mapping.values():
            for p in paths:
                if p not in seen:
                    seen.append(p)
        return seen
    return mapping[target]


def install_skill(src: Path, dst: Path, *, copy: bool, force: bool) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() or dst.is_symlink():
        if dst.is_symlink() and dst.resolve() == src.resolve():
            return "unchanged"
        if not force:
            return "skipped (exists; pass --force to replace)"
        if dst.is_symlink() or dst.is_file():
            dst.unlink()
        else:
            shutil.rmtree(dst)
    if copy:
        shutil.copytree(src, dst)
        return "copied"
    os.symlink(src, dst, target_is_directory=True)
    return "linked"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install CellWiki skills for agent harnesses.")
    parser.add_argument(
        "--target",
        choices=("shared", "claude", "codex", "dsh", "antigravity", "all"),
        default="shared",
        help="Target harness skill directory (default: shared -> ~/.agents/skills)",
    )
    parser.add_argument("--project", type=Path, default=None, help="Install into project-level skill dirs")
    parser.add_argument("--copy", action="store_true", help="Copy files instead of symlinking")
    parser.add_argument("--force", action="store_true", help="Replace existing skill directories")
    args = parser.parse_args(argv)

    for dest_root in target_dirs(args.target, args.project):
        for name in SKILLS:
            status = install_skill(ROOT / name, dest_root / name, copy=args.copy, force=args.force)
            print(f"[{status}] {dest_root / name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
