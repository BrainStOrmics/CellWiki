"""Product command-line interface for the Agentic CellWiki runtime."""

from __future__ import annotations

import argparse
import json
import os
from collections.abc import Sequence
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the stable product CLI: TUI, daemon, KB switching, and desktop development."""

    parser = argparse.ArgumentParser(
        prog="cellwiki",
        description="Agentic CellWiki terminal and daemon runtime",
    )
    parser.add_argument(
        "--kb",
        default=None,
        help="Registered knowledge-base name (or path) to open in the TUI",
    )
    parser.add_argument(
        "--workspace",
        type=Path,
        default=None,
        help="Knowledge-base workspace path to open in the TUI",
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
        help="Knowledge-base workspace (default: active KB or current directory)",
    )
    serve.add_argument(
        "--kb",
        default=None,
        help="Registered knowledge-base name to serve",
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
    serve.add_argument(
        "--host",
        default="127.0.0.1",
        help="Bind host for foreground serving (default: 127.0.0.1)",
    )
    serve.add_argument(
        "--port",
        type=int,
        default=0,
        help="Bind port for foreground serving (default: 0 for random free port)",
    )
    serve.add_argument(
        "--web",
        action="store_true",
        help="Serve the built React/Sigma.js Web UI alongside the API",
    )
    serve.add_argument(
        "--web-dist",
        type=Path,
        default=None,
        help="Explicit path to the built frontend dist/ directory (implies --web)",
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
            help="Knowledge-base workspace (default: active KB or current directory)",
        )
        command.add_argument(
            "--kb",
            default=None,
            help="Registered knowledge-base name",
        )
        command.set_defaults(handler=_run_daemon_command)

    converter = subcommands.add_parser(
        "converter",
        help="Manage the isolated pdf2md document converter environment",
    )
    converter_commands = converter.add_subparsers(
        dest="converter_command", required=True
    )
    conv_status = converter_commands.add_parser(
        "status",
        help="Show managed pdf2md environment status and disk usage",
    )
    conv_status.add_argument(
        "--json",
        action="store_true",
        help="Emit raw JSON status output",
    )
    conv_status.set_defaults(handler=_run_converter_command)

    conv_install = converter_commands.add_parser(
        "install",
        help="Install managed pdf2md Python 3.12 venv and pre-download models",
    )
    conv_install.add_argument(
        "--mirror",
        action="store_true",
        help="Use https://hf-mirror.com when downloading Hugging Face models",
    )
    conv_install.add_argument(
        "--cuda",
        action="store_true",
        help="Install standard PyTorch instead of CPU-only PyTorch",
    )
    conv_install.add_argument(
        "--skip-models",
        action="store_true",
        help="Skip pre-downloading Docling & figpanel model weights",
    )
    conv_install.add_argument(
        "--no-enable",
        action="store_true",
        help="Do not automatically set converters.pdf2md.enabled=true after install",
    )
    conv_install.set_defaults(handler=_run_converter_command)

    conv_uninstall = converter_commands.add_parser(
        "uninstall",
        help="Remove the managed pdf2md venv and isolated model cache",
    )
    conv_uninstall.set_defaults(handler=_run_converter_command)

    kb = subcommands.add_parser(
        "kb",
        help="Manage, switch, seed, or ingest v3 knowledge bases",
    )
    kb_commands = kb.add_subparsers(dest="kb_command", required=True)

    kb_list = kb_commands.add_parser(
        "list",
        help="List all registered CellWiki knowledge bases and page counts",
    )
    kb_list.set_defaults(handler=_run_kb_list)

    kb_current = kb_commands.add_parser(
        "current",
        help="Show the active default knowledge base",
    )
    kb_current.set_defaults(handler=_run_kb_current)

    kb_register = kb_commands.add_parser(
        "register",
        help="Register a named knowledge-base workspace for seamless switching",
    )
    kb_register.add_argument("name", help="Stable database name (e.g. CellWiki-woAB)")
    kb_register.add_argument("path", type=Path, help="Workspace directory path")
    kb_register.add_argument("--description", default="", help="Optional short description")
    kb_register.add_argument("--use", action="store_true", help="Also set as the active default KB")
    kb_register.add_argument("--init", action="store_true", help="Initialize workspace if not yet initialized")
    kb_register.set_defaults(handler=_run_kb_register)

    kb_use = kb_commands.add_parser(
        "use",
        help="Switch the active default knowledge base seamlessly",
    )
    kb_use.add_argument("target", help="Registered KB name (or registered workspace path)")
    kb_use.set_defaults(handler=_run_kb_use)

    kb_unregister = kb_commands.add_parser(
        "unregister",
        help="Remove a knowledge base entry from the registry (files on disk are untouched)",
    )
    kb_unregister.add_argument("name", help="Registered KB name to remove")
    kb_unregister.set_defaults(handler=_run_kb_unregister)

    kb_seed = kb_commands.add_parser(
        "seed",
        help="Populate a workspace with schema.md, assays/, features/, and CL-anchored lineage seeds",
    )
    kb_seed.add_argument(
        "--workspace",
        type=Path,
        default=None,
        help="Knowledge-base workspace (default: active KB or current directory)",
    )
    kb_seed.add_argument(
        "--kb",
        default=None,
        help="Registered knowledge-base name",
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
    kb_ingest.add_argument("--kb", default=None, help="Registered knowledge-base name")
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


def _workspace_from(arguments: argparse.Namespace, *, fallback_to_active: bool = True) -> Path:
    from cellwiki.services.kb_registry import KnowledgeBaseError, resolve_database_workspace

    kb_name = getattr(arguments, "kb", None)
    ws_arg = getattr(arguments, "workspace", None)
    try:
        return resolve_database_workspace(
            kb=kb_name,
            workspace=ws_arg,
            fallback_to_active=fallback_to_active,
        )
    except KnowledgeBaseError as error:
        raise SystemExit(f"cellwiki: {error}") from None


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

    from cellwiki.services.local_daemon import (
        DaemonError,
        ensure_daemon,
        resolve_web_dist,
        run_daemon,
    )

    workspace = _workspace_from(arguments)
    wants_web = bool(arguments.web or arguments.web_dist is not None)
    if arguments.detach and (wants_web or arguments.host != "127.0.0.1" or arguments.port != 0):
        raise SystemExit("cellwiki serve: --detach does not support --web, --host, or --port")
    web_dist: Path | None = None
    if wants_web:
        web_dist = resolve_web_dist(arguments.web_dist)
        if web_dist is None:
            raise SystemExit(
                "cellwiki serve: frontend dist/index.html not found; "
                "build it with `cd frontend && npm ci && npm run build` or pass --web-dist"
            )
    try:
        if arguments.detach:
            coordinates = ensure_daemon(workspace)
            print(
                "CellWiki daemon is running at "
                f"http://127.0.0.1:{coordinates.port} (pid {coordinates.pid})"
            )
        else:
            run_daemon(
                workspace,
                log_level=arguments.log_level,
                host=arguments.host,
                port=arguments.port,
                web_dist=web_dist,
            )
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


def _run_converter_command(arguments: argparse.Namespace) -> None:
    """Dispatch managed pdf2md converter lifecycle commands."""

    from cellwiki.services.pdf2md_env import Pdf2MdEnvironmentManager, Pdf2MdSetupError
    from cellwiki.services.settings_store import SettingsStore

    store = SettingsStore()
    cfg = store.resolve_effective().effective.converters.pdf2md
    env_mgr = Pdf2MdEnvironmentManager(store.config_dir)

    if arguments.converter_command == "status":
        payload = env_mgr.status(cfg)
        if getattr(arguments, "json", False):
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return
        size_mb = payload["disk_usage_bytes"] / (1024 * 1024)
        print(f"PDF2MD environment state : {payload['state']}")
        print(f"Managed venv            : {payload['managed_venv_dir']}")
        print(f"Managed models          : {payload['managed_models_dir']}")
        print(f"Disk usage              : {size_mb:.1f} MB")
        print(
            f"Resolved Python         : {payload['resolved']['python_path'] or '(none)'} "
            f"[{payload['resolved']['python_source']}]"
        )
        print(
            f"Resolved Pipeline       : {payload['resolved']['pipeline_path'] or '(none)'} "
            f"[{payload['resolved']['pipeline_source']}]"
        )
        print(f"Settings enabled        : {cfg.enabled}")
        return

    if arguments.converter_command == "uninstall":
        result = env_mgr.uninstall()
        freed_mb = result["freed_bytes"] / (1024 * 1024)
        if not cfg.python_path.strip() and cfg.enabled:
            store.update_settings(
                {"converters": {"pdf2md": {"enabled": False}}},
                scope="global",
            )
        print(f"Removed managed pdf2md environment (freed {freed_mb:.1f} MB).")
        return

    device = "cuda" if arguments.cuda else "cpu"
    use_mirror = bool(arguments.mirror or cfg.use_hf_mirror)

    def _on_progress(progress) -> None:
        print(
            f"[{progress.stage_index}/{progress.stage_total}] {progress.stage}: "
            f"{progress.message} ({progress.percent}%)"
        )

    try:
        status_after = env_mgr.install(
            use_hf_mirror=use_mirror,
            device=device,  # type: ignore[arg-type]
            pre_download_models=not arguments.skip_models,
            progress_callback=_on_progress,
        )
    except Pdf2MdSetupError as error:
        raise SystemExit(f"cellwiki converter install failed: {error}") from None

    if not arguments.no_enable:
        store.update_settings(
            {"converters": {"pdf2md": {"enabled": True, "use_hf_mirror": use_mirror}}},
            scope="global",
        )
    else:
        store.update_settings(
            {"converters": {"pdf2md": {"use_hf_mirror": use_mirror}}},
            scope="global",
        )
    size_mb = status_after["disk_usage_bytes"] / (1024 * 1024)
    print(f"PDF2MD environment installed ({device.upper()}, {size_mb:.1f} MB).")


def _run_tui(arguments: argparse.Namespace) -> None:
    """Hand the terminal UI to the TypeScript client for the selected KB or cwd."""

    import shutil
    import subprocess
    import sys

    executable = shutil.which("cellwiki-tui")
    if executable is None:
        raise SystemExit(
            "cellwiki TUI requires the TypeScript client; install it with "
            "`npm install -g cellwiki-tui` (Node >= 22)"
        )
    # Preserve cwd default when neither --kb, --workspace, nor CELLWIKI_KB is explicitly given.
    use_explicit = bool(
        getattr(arguments, "kb", None)
        or getattr(arguments, "workspace", None)
        or (os.getenv("CELLWIKI_KB") or "").strip()
    )
    target_ws = _workspace_from(arguments, fallback_to_active=False) if use_explicit else Path.cwd()
    command = [executable, "--workspace", str(target_ws)]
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


def _run_kb_list(arguments: argparse.Namespace) -> None:
    del arguments
    from cellwiki.services.kb_registry import list_databases

    print(json.dumps(list_databases(), ensure_ascii=False, indent=2))


def _run_kb_current(arguments: argparse.Namespace) -> None:
    del arguments
    from cellwiki.services.kb_registry import active_database, list_databases

    act = active_database()
    if act is None:
        print(json.dumps({"active": None, "path": None}, ensure_ascii=False, indent=2))
        return
    listing = list_databases(current_workspace=act.path)
    match = next((d for d in listing["databases"] if d["name"] == act.name), None)
    print(json.dumps(match or {"name": act.name, "path": str(act.path)}, ensure_ascii=False, indent=2))


def _run_kb_register(arguments: argparse.Namespace) -> None:
    from cellwiki.services.kb_registry import KnowledgeBaseError, register_database

    try:
        entry = register_database(
            arguments.name,
            arguments.path,
            description=arguments.description,
            set_active=bool(arguments.use),
            initialize=bool(arguments.init),
        )
    except KnowledgeBaseError as error:
        raise SystemExit(f"cellwiki kb register: {error}") from None
    print(json.dumps(entry, ensure_ascii=False, indent=2))


def _run_kb_use(arguments: argparse.Namespace) -> None:
    from cellwiki.services.kb_registry import KnowledgeBaseError, set_active_database

    try:
        entry = set_active_database(arguments.target)
    except KnowledgeBaseError as error:
        raise SystemExit(f"cellwiki kb use: {error}") from None
    print(json.dumps(entry, ensure_ascii=False, indent=2))


def _run_kb_unregister(arguments: argparse.Namespace) -> None:
    from cellwiki.services.kb_registry import unregister_database

    removed = unregister_database(arguments.name)
    print(json.dumps({"name": arguments.name, "removed": removed}, ensure_ascii=False))


def _run_kb_seed(arguments: argparse.Namespace) -> None:
    """Seed a workspace with bundled v3 assays, features, and CL-anchored lineage pages."""

    import subprocess

    from cellwiki.services.workspace import seed_workspace_knowledge

    workspace = _workspace_from(arguments, fallback_to_active=False)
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
    base_url, api_key = resolve_anthropic_config(
        base_url=arguments.base_url,
        workspace=workspace,
        model=arguments.model,
    )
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
