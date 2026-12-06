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


def main(argv: Sequence[str] | None = None) -> None:
    """Parse product arguments and dispatch to the selected command."""

    arguments = build_parser().parse_args(argv)
    arguments.handler(arguments)


if __name__ == "__main__":
    main()
