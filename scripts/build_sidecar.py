"""Build the Python Product API as a target-named Tauri external binary."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "scripts" / "sidecar_entry.py"
DIST = ROOT / "build" / "sidecar-dist"
WORK = ROOT / "build" / "sidecar-work"
BINARY_DIR = ROOT / "frontend" / "src-tauri" / "binaries"
PDF2MD_BUNDLE_DIR = ROOT / "src" / "cellwiki" / "converters" / "pdf2md_bundle"
TAURI_UV_DIR = ROOT / "frontend" / "src-tauri" / "resources" / "bin"


def target_triple() -> str:
    result = subprocess.run(
        ["rustc", "--print", "host-tuple"],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def stage_uv_binary(uv_bin: str | None = None) -> Path | None:
    """Copy a local uv executable into Tauri resources/bin for one-click setup."""
    source: Path | None = None
    if uv_bin:
        candidate = Path(uv_bin).expanduser().resolve()
        if not candidate.is_file():
            raise SystemExit(f"Specified --uv-bin does not exist: {candidate}")
        source = candidate
    else:
        found = shutil.which("uv")
        if found:
            source = Path(found).resolve()

    if source is None or not source.is_file():
        return None

    TAURI_UV_DIR.mkdir(parents=True, exist_ok=True)
    name = "uv.exe" if sys.platform == "win32" else "uv"
    dest = TAURI_UV_DIR / name
    shutil.copy2(source, dest)
    return dest


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Build CellWiki sidecar executable.")
    parser.add_argument(
        "--bundle-uv",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Stage uv executable into frontend/src-tauri/resources/bin (default: true)",
    )
    parser.add_argument(
        "--uv-bin",
        default=None,
        help="Optional explicit path to uv executable to stage",
    )
    args = parser.parse_args(argv)

    try:
        import PyInstaller.__main__
    except ImportError as error:
        raise SystemExit("Install the desktop extra before building: uv sync --extra desktop") from error

    for directory in (DIST, WORK):
        if directory.exists():
            shutil.rmtree(directory)
    BINARY_DIR.mkdir(parents=True, exist_ok=True)

    pyinstaller_args = [
        str(ENTRY),
        "--name",
        "cellwiki-sidecar",
        "--onefile",
        "--noconfirm",
        "--clean",
        "--distpath",
        str(DIST),
        "--workpath",
        str(WORK),
        "--specpath",
        str(ROOT / "build"),
        "--collect-all",
        "cellwiki",
        "--collect-all",
        "deepagents",
        "--collect-all",
        "langgraph",
        "--copy-metadata",
        "cellwiki",
    ]
    if PDF2MD_BUNDLE_DIR.is_dir():
        pyinstaller_args.extend(
            [
                "--add-data",
                f"{PDF2MD_BUNDLE_DIR}{os.pathsep}cellwiki/converters/pdf2md_bundle",
            ]
        )
    pyinstaller_args.extend(
        [
            # Development-only test frameworks and external heavy pdf2md deps must not inflate the binary.
            "--exclude-module",
            "pytest",
            "--exclude-module",
            "mypy",
            "--exclude-module",
            "ruff",
            "--exclude-module",
            "docling",
            "--exclude-module",
            "torch",
            "--exclude-module",
            "figpanel",
            "--exclude-module",
            "cv2",
            "--exclude-module",
            "fitz",
            "--exclude-module",
            "ultralytics",
        ]
    )

    PyInstaller.__main__.run(pyinstaller_args)
    extension = ".exe" if sys.platform == "win32" else ""
    built = DIST / f"cellwiki-sidecar{extension}"
    target = BINARY_DIR / f"cellwiki-sidecar-{target_triple()}{extension}"
    shutil.copy2(built, target)
    print(target)
    if args.bundle_uv:
        staged_uv = stage_uv_binary(args.uv_bin)
        if staged_uv is not None:
            print(f"Staged uv binary: {staged_uv}")


if __name__ == "__main__":
    main()
