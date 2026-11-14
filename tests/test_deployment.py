from pathlib import Path

import pytest

from esp32_cli.deployment import DeploymentError, build_deployment_plan


def test_plan_excludes_common_content_and_keeps_source_files(tmp_path: Path) -> None:
    (tmp_path / "main.py").write_text("print(1)")
    (tmp_path / ".env").write_text("secret")
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "app.py").write_text("pass")

    plan = build_deployment_plan(tmp_path, (".env",))

    assert [file.remote_path for file in plan.files] == ["/app/main.py", "/app/src/app.py"]
    assert plan.directories == ("/app/src",)


def test_plan_rejects_missing_or_non_directory_source(tmp_path: Path) -> None:
    with pytest.raises(DeploymentError, match="does not exist"):
        build_deployment_plan(tmp_path / "missing", ())
    file = tmp_path / "file.py"
    file.write_text("pass")
    with pytest.raises(DeploymentError, match="directory"):
        build_deployment_plan(file, ())

