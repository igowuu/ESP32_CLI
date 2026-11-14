"""Command-line application for MicroPython device workflows."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Callable

from .config import ConfigurationError, load_configuration, resolve_port
from .deployment import DeploymentError, build_deployment_plan
from .device import DeviceError, DeviceStatus, MpremoteDevice


def _parser() -> argparse.ArgumentParser:
    """Builds the command-line parser."""
    parser = argparse.ArgumentParser(prog="esp32", description="Manage a MicroPython device.")
    parser.add_argument("--port", help="serial port or URL for the device")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (
        ("status", "report device reachability and information"),
        ("reset", "perform a soft MicroPython reset"),
        ("repl", "open an interactive MicroPython REPL"),
    ):
        command = subparsers.add_parser(name, help=help_text)
        command.add_argument("--port", default=argparse.SUPPRESS)
    deploy = subparsers.add_parser("deploy", help="replace /app with a local source tree")
    deploy.add_argument("--port", default=argparse.SUPPRESS)
    deploy.add_argument("path", type=Path)
    deploy.add_argument("--yes", action="store_true", help="skip confirmation")
    clear = subparsers.add_parser("clear", help="remove user code from /app")
    clear.add_argument("--port", default=argparse.SUPPRESS)
    clear.add_argument("--all", action="store_true", help="also remove /boot.py and /main.py")
    clear.add_argument("--yes", action="store_true", help="skip confirmation")
    listing = subparsers.add_parser("ls", help="list a remote directory")
    listing.add_argument("--port", default=argparse.SUPPRESS)
    listing.add_argument("path", nargs="?", default="/app")
    run = subparsers.add_parser("run", help="execute an existing remote file")
    run.add_argument("--port", default=argparse.SUPPRESS)
    run.add_argument("file")
    return parser


def _confirm(message: str, bypass: bool, input_function: Callable[[str], str] = input) -> bool:
    """Requests destructive-operation confirmation unless explicitly bypassed."""
    return bypass or input_function(f"{message} [y/N] ").strip().lower() in {"y", "yes"}


def _device(port: str | None) -> MpremoteDevice:
    """Loads configuration and creates a device adapter."""
    configuration = load_configuration(Path.cwd(), port)
    selected_port = resolve_port(
        configuration.port,
        lambda: MpremoteDevice.list_usable_devices(),
    )
    return MpremoteDevice(selected_port)


def _print_status(status: DeviceStatus) -> None:
    """Prints status fields with explicit unavailable values."""
    print(f"Reachable: {'yes' if status.reachable else 'no'}")
    print(f"MicroPython version: {status.version or 'unavailable'}")
    print(f"Board: {status.board or 'unavailable'}")
    print(f"Platform: {status.platform or 'unavailable'}")


def main(argv: list[str] | None = None) -> int:
    """Runs the CLI and returns a process exit status."""
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "deploy":
            configuration = load_configuration(Path.cwd(), args.port)
            plan = build_deployment_plan(args.path, configuration.exclusions)
            if not _confirm(f"Replace contents of /app from {args.path}?", args.yes):
                print("Deployment cancelled.")
                return 0
            device = _device(args.port)
            device.clear()
            device.make_directory("/app")
            for directory in plan.directories:
                device.make_directory(directory)
            for file in plan.files:
                device.copy_file(file.source, file.remote_path)
            print(f"Deployed {len(plan.files)} file(s) to /app.")
            return 0
        if args.command == "clear":
            if not _confirm("Remove device user code?", args.yes):
                print("Clearing cancelled.")
                return 0
            _device(args.port).clear(args.all)
            print("Device user code cleared.")
            return 0
        device = _device(args.port)
        if args.command == "status":
            _print_status(device.status())
        elif args.command == "ls":
            print(device.list_directory(args.path), end="")
        elif args.command == "run":
            print(device.run_file(args.file), end="")
        elif args.command == "reset":
            device.reset()
            print("Device reset.")
        elif args.command == "repl":
            device.repl()
        return 0
    except (ConfigurationError, DeploymentError, DeviceError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

