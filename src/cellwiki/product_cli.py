"""Product command-line interface for the Agentic CellWiki runtime."""

from __future__ import annotations

import argparse
import json
import os
from collections.abc import Sequence
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the stable product CLI: TUI, daemon, and desktop development."""

    parser = argparse.ArgumentParser(
        prog="cellwiki",
        description="Agentic CellWiki terminal and daemon runtime",
    )
    subcommands = parser.add_subparsers(dest="command", required=False)

    development = subcommands.add_parser(
        "dev",
        help="Start the Product API and Tauri desktop application",
    )
    development.add_argument(
        "--no-desktop",
        action="store_true",
        help="Start only backend services",
    )
    development.add_argument(
        "--reuse-ports",
        action="store_true",
        help="Reuse already occupied development ports after explicit approval",
    )
    development.set_defaults(handler=_run_development_runtime)

    serve = subcommands.add_parser(
        "serve",
        help="Run the local CellWiki daemon for one workspace",
    )
    serve.add_argument(
        "--workspace",
        type=Path,
        default=None,
        help="Knowledge-base workspace (default: current directory)",
    )
    serve.add_argument(
        "--detach",
        action="store_true",
        help="Start in the background and return once healthy",
    )
    serve.add_argument(
        "--log-level",
        default=None,
        help="Override the workspace log level",
    )
    serve.set_defaults(handler=_run_serve)

    daemon = subcommands.add_parser(
        "daemon",
        help="Manage the local CellWiki daemon",
    )
    daemon_commands = daemon.add_subparsers(dest="daemon_command", required=True)
    for name, help_text in (
        ("status", "Show daemon status for one workspace"),
        ("stop", "Stop the daemon for one workspace"),
        ("restart", "Restart the daemon for one workspace"),
    ):
        command = daemon_commands.add_parser(name, help=help_text)
        command.add_argument(
            "--workspace",
            type=Path,
            default=None,
            help="Knowledge-base workspace (default: current directory)",
        )
        command.set_defaults(handler=_run_daemon_command)

    kb = subcommands.add_parser(
        "kb",
        help="Seed or ingest v3 knowledge-base pages into a workspace",
    )
    kb_commands = kb.add_subparsers(dest="kb_command", required=True)

    kb_seed = kb_commands.add_parser(
        "seed",
        help="Populate a workspace with schema.md, assays/, features/, and CL-anchored lineage seeds",
    )
    kb_seed.add_argument(
        "--workspace",
        type=Path,
        default=None,
        help="Knowledge-base workspace (default: current directory)",
    )
    kb_seed.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing seed pages if already present",
    )
    kb_seed.add_argument(
        "--commit",
        action="store_true",
        help="Create a git commit for seeded files",
    )
    kb_seed.set_defaults(handler=_run_kb_seed)

    kb_ingest = kb_commands.add_parser(
        "ingest-emd",
        help="Run the 3-stage Manifest eMD ingestion pipeline into a v3 workspace",
    )
    kb_ingest.add_argument("emd_path", type=Path, help="Path to enhanced Markdown (.md) paper")
    kb_ingest.add_argument("--workspace", type=Path, default=None, help="Target workspace path")
    kb_ingest.add_argument("--source-id", required=True, help="Stable paper source slug")
    kb_ingest.add_argument("--authors", required=True, help="APA authors (e.g. 'Chen, X., et al.')")
    kb_ingest.add_argument("--year", type=int, required=True, help="Publication year")
    kb_ingest.add_argument("--title", required=True, help="Paper title")
    kb_ingest.add_argument("--journal", required=True, help="Journal name (looked up in journal_if.tsv)")
    kb_ingest.add_argument("--doi", default=None, help="Optional DOI")
    kb_ingest.add_argument("--model", default="deepseek-v4.1-flash-1214", help="Anthropic-compatible model id")
    kb_ingest.add_argument("--base-url", default=None, help="Optional Anthropic-compatible base URL")
    kb_ingest.add_argument("--stage0-only", action="store_true", help="Only run Stage 0 cleaner and print stats")
    kb_ingest.add_argument("--commit", action="store_true", help="Commit ingested changes to workspace git")
    kb_ingest.set_defaults(handler=_run_kb_ingest_emd)

    parser.set_defaults(handler=_run_tui)
    return parser


def _workspace_from(arguments: argparse.Namespace) -> Path:
    return Path(arguments.workspace or Path.cwd()).expanduser().resolve()


def _run_development_runtime(arguments: argparse.Namespace) -> None:
    """Run the owned development processes selected by product CLI flags."""

    from cellwiki.config import settings
    from cellwiki.dev_runtime import DevelopmentRuntime

    DevelopmentRuntime(
        settings.project_root,
        include_desktop=not arguments.no_desktop,
        reuse_ports=arguments.reuse_ports,
    ).run()


def _run_serve(arguments: argparse.Namespace) -> None:
    """Run the local daemon in the foreground or detach it."""

    from cellwiki.services.local_daemon import DaemonError, ensure_daemon, run_daemon

    workspace = _workspace_from(arguments)
    try:
        if arguments.detach:
            coordinates = ensure_daemon(workspace)
            print(
                "CellWiki daemon is running at "
                f"http://127.0.0.1:{coordinates.port} (pid {coordinates.pid})"
            )
        else:
            run_daemon(workspace, log_level=arguments.log_level)
    except DaemonError as error:
        raise SystemExit(f"cellwiki serve: {error}") from None


def _run_daemon_command(arguments: argparse.Namespace) -> None:
    """Dispatch one daemon lifecycle subcommand."""

    from cellwiki.services.local_daemon import daemon_status, restart_daemon, stop_daemon

    workspace = _workspace_from(arguments)
    if arguments.daemon_command == "status":
        print(json.dumps(daemon_status(workspace), ensure_ascii=False, indent=2))
    elif arguments.daemon_command == "stop":
        stopped = stop_daemon(workspace)
        print(
            "CellWiki daemon stopped."
            if stopped
            else "No CellWiki daemon is registered for this workspace."
        )
    else:
        coordinates = restart_daemon(workspace)
        print(
            "CellWiki daemon restarted at "
            f"http://127.0.0.1:{coordinates.port} (pid {coordinates.pid})"
        )


def _run_tui(arguments: argparse.Namespace) -> None:
    """Hand the terminal UI to the TypeScript client for the current directory."""

    import shutil
    import subprocess
    import sys

    executable = shutil.which("cellwiki-tui")
    if executable is None:
        raise SystemExit(
            "cellwiki TUI requires the TypeScript client; install it with "
            "`npm install -g cellwiki-tui` (Node >= 22)"
        )
    command = [executable, "--workspace", str(Path.cwd())]
    environment = {**os.environ, "CELLWIKI_PYTHON": sys.executable}
    if os.name == "nt" and executable.lower().endswith((".cmd", ".bat")):
        command = [
            os.environ.get("COMSPEC", "cmd.exe"),
            "/d",
            "/s",
            "/c",
            *command,
        ]
    try:
        return_code = subprocess.call(command, env=environment)
    except OSError as error:
        raise SystemExit(f"cellwiki TUI failed to start: {error}") from None
    raise SystemExit(return_code)


def _run_kb_seed(arguments: argparse.Namespace) -> None:
    """Seed a workspace with bundled v3 assays, features, and CL-anchored lineage pages."""

    import subprocess

    from cellwiki.services.workspace import seed_workspace_knowledge

    workspace = _workspace_from(arguments)
    written = seed_workspace_knowledge(workspace, overwrite=bool(arguments.overwrite))
    if arguments.commit and written:
        subprocess.run(["git", "-C", str(workspace), "add", "--all"], check=True, capture_output=True)
        subprocess.run(
            ["git", "-C", str(workspace), "commit", "-m", "chore(seed): populate v3 seed knowledge base"],
            check=True,
            capture_output=True,
        )
    print(
        json.dumps(
            {"workspace": str(workspace), "written_count": len(written), "committed": bool(arguments.commit and written)},
            ensure_ascii=False,
        )
    )


def _run_kb_ingest_emd(arguments: argparse.Namespace) -> None:
    """Run Stage 0 (or full 3-stage Manifest) eMD ingestion into one workspace."""

    import subprocess

    from cellwiki.services.emd_ingest import (
        HttpAnthropicTransport,
        PaperSource,
        clean_emd_file,
        ingest_emd_paper,
        resolve_anthropic_config,
    )

    emd_path = Path(arguments.emd_path).expanduser().resolve()
    if arguments.stage0_only:
        _, stats = clean_emd_file(emd_path)
        print(json.dumps(stats, ensure_ascii=False, indent=2))
        return

    workspace = _workspace_from(arguments)
    base_url, api_key = resolve_anthropic_config(base_url=arguments.base_url)
    transport = HttpAnthropicTransport(base_url=base_url, api_key=api_key, model=arguments.model)
    paper = PaperSource(
        source_id=arguments.source_id,
        emd_path=emd_path,
        authors=arguments.authors,
        year=arguments.year,
        title=arguments.title,
        journal=arguments.journal,
        doi=arguments.doi,
    )
    report = ingest_emd_paper(workspace, paper, transport)
    if arguments.commit:
        subprocess.run(["git", "-C", str(workspace), "add", "--all"], check=True, capture_output=True)
        subprocess.run(
            ["git", "-C", str(workspace), "commit", "-m", f"feat(ingest): {paper.source_id}"],
            check=True,
            capture_output=True,
        )
    print(
        json.dumps(
            {
                "source_id": report.source_id,
                "elapsed_s": report.elapsed_s,
                "manifest_count": len(report.manifest),
                "touched_paths": report.touched_paths,
                "l0_errors": report.lint_report["error_count"],
                "l1_warnings": report.lint_report["warning_count"],
                "ref_audits_ok": all(a.ok for a in report.ref_audits),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


def main(argv: Sequence[str] | None = None) -> None:
    """Parse product arguments and dispatch to the selected command."""

    arguments = build_parser().parse_args(argv)
    arguments.handler(arguments)


if __name__ == "__main__":
    main()
