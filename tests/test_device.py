import subprocess
import sys

import pytest

from esp32_cli.device import DeviceError, MpremoteDevice


def test_repl_delegates_to_mpremote_with_terminal_streams(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[tuple[list[str], bool]] = []

    def capture_run(
        command: list[str], *, check: bool
    ) -> subprocess.CompletedProcess[str]:
        calls.append((command, check))
        return subprocess.CompletedProcess(args=command, returncode=0)

    monkeypatch.setattr(subprocess, "run", capture_run)

    MpremoteDevice("COM7").repl()

    assert calls == [
        (
            [
                sys.executable,
                "-m",
                "mpremote",
                "connect",
                "port:COM7",
                "repl",
            ],
            False,
        )
    ]


def test_repl_startup_failure_is_exposed(monkeypatch: pytest.MonkeyPatch) -> None:
    def failed_run(
        _command: list[str], *, check: bool
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(args=[], returncode=2)

    monkeypatch.setattr(subprocess, "run", failed_run)

    with pytest.raises(DeviceError, match="REPL failed"):
        MpremoteDevice("COM7").repl()


def test_mpremote_failure_is_exposed(monkeypatch: pytest.MonkeyPatch) -> None:
    def failed_run(*args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(
            args=[], returncode=2, stdout="", stderr="device unavailable"
        )

    monkeypatch.setattr(subprocess, "run", failed_run)

    with pytest.raises(DeviceError, match="device unavailable"):
        MpremoteDevice("COM7").reset()


def test_make_directory_uses_micropython_compatible_directory_creation(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    commands: list[tuple[str, ...]] = []

    def capture_run(
        _device: MpremoteDevice,
        *arguments: str,
        input_text: str | None = None,
    ) -> str:
        commands.append(arguments)
        return ""

    monkeypatch.setattr(MpremoteDevice, "_run", capture_run)

    MpremoteDevice("COM7").make_directory("/app/src")

    assert commands == [
        (
            "exec",
            "import os\n"
            "path='/app/src'\n"
            "current=''\n"
            "for part in path.strip('/').split('/'):\n"
            " current += '/'+part\n"
            " try:\n"
            "  os.mkdir(current)\n"
            " except OSError:\n"
            "  if not (os.stat(current)[0] & 0x4000): raise\n",
        )
    ]
