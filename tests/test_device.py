import subprocess

import pytest

from esp32_cli.device import DeviceError, MpremoteDevice


def test_mpremote_failure_is_exposed(monkeypatch: pytest.MonkeyPatch) -> None:
    def failed_run(*args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(
            args=[], returncode=2, stdout="", stderr="device unavailable"
        )

    monkeypatch.setattr(subprocess, "run", failed_run)

    with pytest.raises(DeviceError, match="device unavailable"):
        MpremoteDevice("COM7").reset()
