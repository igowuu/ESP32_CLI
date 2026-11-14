"""Configuration loading and port resolution."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from platformdirs import user_config_dir


DEFAULT_EXCLUSIONS: tuple[str, ...] = (
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "__pycache__",
    "*.pyc",
    ".idea",
    ".vscode",
    ".env",
    ".env.*",
    "dist",
    "build",
    "*.egg-info",
)


class ConfigurationError(ValueError):
    """Indicates invalid or ambiguous CLI configuration."""


@dataclass(frozen=True)
class Configuration:
    """Stores the selected port and deployment exclusion patterns."""

    port: str | None
    exclusions: tuple[str, ...]


def _read_toml(path: Path) -> dict[str, object]:
    """Reads a TOML file or returns an empty mapping when it is absent."""
    if not path.exists():
        return {}
    try:
        with path.open("rb") as file:
            value = tomllib.load(file)
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise ConfigurationError(f"Invalid configuration file {path}: {error}") from error
    return value


def _read_settings(path: Path, *, project: bool) -> tuple[str | None, tuple[str, ...] | None]:
    """Reads supported settings from one project or user configuration file."""
    data = _read_toml(path)
    if project:
        tool = data.get("tool", {})
        if not isinstance(tool, dict):
            raise ConfigurationError(f"{path}: tool configuration must be a table")
        section: object = tool.get("esp32", {})
    else:
        section = data.get("esp32", {})
    if not isinstance(section, dict):
        raise ConfigurationError(f"{path}: esp32 configuration must be a table")
    port = section.get("port")
    if port is not None and (not isinstance(port, str) or not port.strip()):
        raise ConfigurationError(f"{path}: port must be a non-empty string")
    exclusions = section.get("exclusions")
    parsed_exclusions: tuple[str, ...] | None = None
    if exclusions is not None:
        if not isinstance(exclusions, list) or not all(
            isinstance(pattern, str) and pattern for pattern in exclusions
        ):
            raise ConfigurationError(f"{path}: exclusions must be a list of non-empty strings")
        parsed_exclusions = tuple(exclusions)
    replace_defaults = section.get("replace_default_exclusions", False)
    if not isinstance(replace_defaults, bool):
        raise ConfigurationError(f"{path}: replace_default_exclusions must be a boolean")
    if parsed_exclusions is not None and replace_defaults:
        return port, parsed_exclusions
    if parsed_exclusions is not None:
        return port, DEFAULT_EXCLUSIONS + parsed_exclusions
    return port, None


def load_configuration(
    project_root: Path,
    command_port: str | None = None,
    *,
    config_directory: Path | None = None,
) -> Configuration:
    """Loads settings using command-line, project, then user precedence."""
    project_port, project_exclusions = _read_settings(
        project_root / "pyproject.toml", project=True
    )
    user_path = (config_directory or Path(user_config_dir("esp32", appauthor=False))) / "config.toml"
    user_port, user_exclusions = _read_settings(user_path, project=False)
    port = command_port or project_port or user_port
    if command_port is not None and not command_port.strip():
        raise ConfigurationError("The command-line port must not be empty")
    exclusions = project_exclusions or user_exclusions or DEFAULT_EXCLUSIONS
    return Configuration(port=port, exclusions=exclusions)


def resolve_port(
    configured_port: str | None,
    list_devices: Callable[[], list[str]],
) -> str:
    """Resolves a configured port or exactly one usable connected device."""
    if configured_port:
        return configured_port
    devices = list_devices()
    if len(devices) == 1:
        return devices[0]
    if not devices:
        raise ConfigurationError(
            "No usable MicroPython device was found; connect a device or provide --port."
        )
    raise ConfigurationError(
        "Multiple usable devices were found; provide --port to select one: "
        + ", ".join(devices)
    )

