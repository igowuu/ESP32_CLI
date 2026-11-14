"""The stateless mpremote integration boundary."""

from __future__ import annotations

import ast
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


class DeviceError(RuntimeError):
    """Indicates a failed device or mpremote operation."""


@dataclass(frozen=True)
class DeviceStatus:
    """Reports reachability and optional device identity information."""

    reachable: bool
    version: str | None
    board: str | None
    platform: str | None


class MpremoteDevice:
    """Runs independent mpremote operations against one selected port."""

    def __init__(self, port: str, executable: str = "mpremote") -> None:
        self._port = port
        self._executable = executable

    def _command(self) -> list[str]:
        """Builds a portable command for the configured mpremote executable."""
        if self._executable == "mpremote":
            return [sys.executable, "-m", "mpremote"]
        return [self._executable]

    def _run(self, *arguments: str, input_text: str | None = None) -> str:
        """Runs mpremote and raises a diagnostic error on failure."""
        command = [
            *self._command(),
            "connect",
            f"port:{self._port}",
            *arguments,
        ]
        result = subprocess.run(
            command, input=input_text, capture_output=True, text=True, check=False
        )
        if result.returncode:
            detail = (result.stderr or result.stdout).strip()
            raise DeviceError(f"mpremote operation failed ({result.returncode}): {detail}")
        return result.stdout

    @staticmethod
    def list_usable_devices(executable: str = "mpremote") -> list[str]:
        """Returns serial ports reported as usable by mpremote."""
        command = (
            [sys.executable, "-m", "mpremote"]
            if executable == "mpremote"
            else [executable]
        )
        result = subprocess.run(
            [*command, "connect", "list"], capture_output=True, text=True, check=False
        )
        if result.returncode:
            detail = (result.stderr or result.stdout).strip()
            raise DeviceError(f"Unable to enumerate devices: {detail}")
        devices: list[str] = []
        for line in result.stdout.splitlines():
            parts = line.split()
            if (
                len(parts) >= 4
                and parts[2] != "0000:0000"
                and parts[0] not in devices
            ):
                devices.append(parts[0])
        return devices

    def clear(self, include_root_files: bool = False) -> None:
        """Removes only application files, optionally including boot entry points."""
        paths = ["/app"]
        if include_root_files:
            paths.extend(["/boot.py", "/main.py"])
        script = (
            "import os\n"
            f"paths={paths!r}\n"
            "def remove(path):\n"
            " try:\n"
            "  entries=os.ilistdir(path)\n"
            " except OSError:\n"
            "  return\n"
            " for entry in entries:\n"
            "  child=path.rstrip('/')+'/'+entry[0]\n"
            "  if entry[1] & 0x4000: remove(child); os.rmdir(child)\n"
            "  else: os.remove(child)\n"
            "for path in paths:\n"
            " if path == '/app': remove(path)\n"
            " elif path[1:] in os.listdir('/'):\n"
            "  os.remove(path)\n"
        )
        self._run("exec", script)

    def make_directory(self, path: str) -> None:
        """Creates a remote directory and its parents when needed."""
        script = (
            "import os\n"
            f"path={path!r}\n"
            "current=''\n"
            "for part in path.strip('/').split('/'):\n"
            " current += '/'+part\n"
            " try:\n"
            "  os.mkdir(current)\n"
            " except OSError:\n"
            "  if not (os.stat(current)[0] & 0x4000): raise\n"
        )
        self._run("exec", script)

    def copy_file(self, source: Path, destination: str) -> None:
        """Copies one local file to a remote path."""
        self._run("fs", "cp", str(source), f":{destination}")

    def list_directory(self, path: str = "/app") -> str:
        """Returns the remote directory listing."""
        return self._run("fs", "ls", f":{path}")

    def run_file(self, path: str) -> str:
        """Executes an existing remote Python file."""
        return self._run("exec", f"exec(open({path!r}).read(), {{'__name__': '__main__'}})")

    def reset(self) -> None:
        """Performs a MicroPython soft reset."""
        self._run("soft-reset")

    def repl(self) -> None:
        """Delegates an interactive session to mpremote's standard REPL."""
        command = [
            *self._command(),
            "connect",
            f"port:{self._port}",
            "repl",
        ]
        result = subprocess.run(command, check=False)
        if result.returncode:
            raise DeviceError(
                f"mpremote REPL failed with exit status {result.returncode}"
            )

    def status(self) -> DeviceStatus:
        """Reads reachability and available MicroPython identity information."""
        output = self._run(
            "exec",
            "import sys\n"
            "print('ESP32CLI_STATUS:'+repr({"
            "'version':sys.version,"
            "'platform':sys.platform,"
            "'board':getattr(getattr(sys,'implementation',None),'_machine',None)"
            "}))",
        )
        marker = "ESP32CLI_STATUS:"
        payload = next(
            (line[len(marker):] for line in output.splitlines() if line.startswith(marker)),
            None,
        )
        if payload is None:
            return DeviceStatus(True, None, None, None)
        try:
            values = ast.literal_eval(payload)
        except (ValueError, SyntaxError):
            return DeviceStatus(True, None, None, None)
        if not isinstance(values, dict):
            return DeviceStatus(True, None, None, None)
        return DeviceStatus(
            True,
            values.get("version"),
            values.get("board"),
            values.get("platform"),
        )

