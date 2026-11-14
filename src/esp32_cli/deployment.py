"""Local deployment planning."""

from __future__ import annotations

import fnmatch
from dataclasses import dataclass
from pathlib import Path


class DeploymentError(ValueError):
    """Indicates an invalid local deployment source."""


@dataclass(frozen=True)
class DeploymentFile:
    """Describes one source file and its relative remote destination."""

    source: Path
    remote_path: str


@dataclass(frozen=True)
class DeploymentPlan:
    """Contains the complete, filtered deployment tree."""

    directories: tuple[str, ...]
    files: tuple[DeploymentFile, ...]


def _excluded(relative_path: Path, patterns: tuple[str, ...]) -> bool:
    """Returns whether a path or one of its components matches an exclusion."""
    path_text = relative_path.as_posix()
    return any(
        fnmatch.fnmatch(path_text, pattern)
        or fnmatch.fnmatch(relative_path.name, pattern)
        or any(fnmatch.fnmatch(part, pattern) for part in relative_path.parts)
        for pattern in patterns
    )


def build_deployment_plan(source: Path, patterns: tuple[str, ...]) -> DeploymentPlan:
    """Builds a deterministic deployment plan for a source directory."""
    source = source.expanduser().resolve()
    if not source.exists():
        raise DeploymentError(f"Deployment source does not exist: {source}")
    if not source.is_dir():
        raise DeploymentError(f"Deployment source must be a directory: {source}")
    directories: list[str] = []
    files: list[DeploymentFile] = []
    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        if _excluded(relative, patterns):
            continue
        if path.is_symlink():
            raise DeploymentError(f"Deployment source contains a symlink: {path}")
        if path.is_dir():
            directories.append("/app/" + relative.as_posix())
        elif path.is_file():
            files.append(
                DeploymentFile(path, "/app/" + relative.as_posix())
            )
        else:
            raise DeploymentError(f"Deployment source contains unsupported path: {path}")
    return DeploymentPlan(tuple(directories), tuple(files))

