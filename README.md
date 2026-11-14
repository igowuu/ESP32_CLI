# ESP32 MicroPython CLI

> Disclaimer: This codebase (including this README) is created entirely by AI with humans planning only code structure and design. 

Install locally with Python 3.11 or newer:

```text
pip install -e .
```

The `esp32` command uses `mpremote`. Each command opens and closes its own
device connection. Select a device with `--port PORT`; otherwise the CLI uses
`[tool.esp32].port` in the project `pyproject.toml`, then
`%APPDATA%\esp32\config.toml` on Windows (or the platform-standard
`platformdirs` application configuration directory). If no port is configured,
exactly one usable device must be connected.

## Commands

* `esp32 status` reports reachability and available MicroPython, board, and
  platform information.
* `esp32 deploy PATH` replaces `/app` with the filtered local source tree.
  It prompts for confirmation; use `--yes` for scripts.
* `esp32 clear` removes user code from `/app`. `esp32 clear --all` also removes
  only `/boot.py` and `/main.py`. Both support `--yes`.
* `esp32 ls` lists `/app` (or `esp32 ls /other/path`).
* `esp32 run FILE` executes an existing remote Python file.
* `esp32 reset` performs a soft MicroPython reset.
* `esp32 repl` opens the standard interactive MicroPython REPL without
  changing the device directory. Exit with `Ctrl-]` or `Ctrl-X`, as supported
  by `mpremote`; `Ctrl-D` is passed through with standard MicroPython
  behavior.

## Configuration

Project configuration belongs in the root `pyproject.toml`:

```toml
[tool.esp32]
port = "COM7"
exclusions = ["samples", "*.secret"]
replace_default_exclusions = false
```

User configuration uses the same keys under `[esp32]` in `config.toml`.
Exclusions are glob patterns matched against path names and relative paths.
They extend built-in exclusions by default. Set
`replace_default_exclusions = true` to replace them. Built-in exclusions cover
version-control metadata, virtual environments, caches, editor metadata,
environment secrets, and build artifacts.

