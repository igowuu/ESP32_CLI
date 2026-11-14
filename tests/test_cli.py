from esp32_cli.cli import _confirm, _parser


def test_all_commands_parse() -> None:
    for arguments in (
        ["status"],
        ["deploy", "."],
        ["clear"],
        ["clear", "--all", "--yes"],
        ["ls"],
        ["run", "/app/main.py"],
        ["reset"],
        ["repl"],
    ):
        assert _parser().parse_args(arguments).command in {
            "status",
            "deploy",
            "clear",
            "ls",
            "run",
            "reset",
            "repl",
        }


def test_confirmation_can_be_explicitly_bypassed_or_declined() -> None:
    assert _confirm("replace", True, lambda _: "n")
    assert not _confirm("replace", False, lambda _: "n")

