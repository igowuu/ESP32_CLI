from pathlib import Path

import pytest

from esp32_cli.config import ConfigurationError, load_configuration, resolve_port


def test_command_port_overrides_project_and_user(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text('[tool.esp32]\nport="project"\n')
    user = tmp_path / "user"
    user.mkdir()
    (user / "config.toml").write_text('[esp32]\nport="user"\n')

    configuration = load_configuration(tmp_path, "command", config_directory=user)

    assert configuration.port == "command"


def test_invalid_project_configuration_does_not_fall_back(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text('[tool.esp32]\nport=42\n')

    with pytest.raises(ConfigurationError, match="port must be"):
        load_configuration(tmp_path)


@pytest.mark.parametrize("devices, message", [([], "No usable"), (["a", "b"], "Multiple")])
def test_automatic_selection_requires_exactly_one_device(
    devices: list[str], message: str
) -> None:
    with pytest.raises(ConfigurationError, match=message):
        resolve_port(None, lambda: devices)

