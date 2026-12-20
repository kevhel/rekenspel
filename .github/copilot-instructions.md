# Rekenspel repository instructions

## Project and runtime

- This is a small Python terminal application using a `src/` package layout.
- Python 3.14 is required and selected by `.python-version`.
- Dependencies and the lockfile are managed with `uv`; use `pyproject.toml` and `uv.lock` together.
- The application is Dutch-language: preserve Dutch function, variable, prompt, and feedback text unless a change explicitly introduces localization.

## Build and run

Install or refresh the environment from the lockfile:

```bash
uv sync --frozen
```

Run the game:

```bash
uv run rekenspel
```

The installed console command targets `rekenspel.main:main`. The Docker image still launches the module file directly:

```bash
uv run --no-sync python src/rekenspel/main.py
```

Build and run the container:

```bash
docker build -t rekenspel .
docker run --rm -it rekenspel
```

## Tests and lint

- There is currently no test suite, pytest configuration, or test directory.
- There is no configured formatter or linter.
- A basic syntax check is:

```bash
uv run --no-sync python -m compileall -q src
```

Create a standalone executable locally with:

```bash
uv run pyinstaller --clean --noconfirm --onefile --name rekenspel --specpath build/pyinstaller src/rekenspel/main.py
```

## Architecture

- `src/rekenspel/main.py` is the current interactive implementation used by the package console command and `Dockerfile`. It owns terminal setup, menus, exercise generation, answer validation, feedback, and scoring.
- `src/rekenspel/__init__.py` is intentionally minimal; the console command points directly to `rekenspel.main:main`.
- Exercise data is generated in-memory with NumPy: choose a total, choose a left operand/split, and derive the right operand. Split and sum/subtraction modes are presentations of the same `total = left + right` relationship.
- The terminal UI uses `colorama` and `art` for colors and ASCII banners. `main.py` also emits ANSI screen-clear sequences directly.

## Code conventions

- Keep runtime behavior self-contained in the `src/rekenspel` package.
- Public exercise helpers return `(ga_verder, was_juist)` from `oefening`: the first value means the session should continue, and the second records whether the answer was correct.
- `stop` is the answer-session exit value in `main.py`; handle it through `vraag_getal(..., sta_stop_toe=True)` rather than by mixing exit parsing into exercise rendering.
- Random integer ranges are inclusive. Reuse `willekeurig_getal(max_val, min_val=...)` instead of adding separate random-number implementations.
- Split exercises must keep all values consistent: `totaal = links + rechts`. When rendering a missing split field, set `juist` to the missing field's value.
- Preserve terminal behavior: `clear_screen()` resets and repositions the main-screen implementation, while `main_v2.py` wraps the session in a Blessed fullscreen context.
- Dependency changes must update both `pyproject.toml` and `uv.lock` with `uv add` or `uv lock`; do not hand-edit lock resolution.
- Releases are tag-driven by `.github/workflows/release.yml`; tags matching `v*` build Windows, Linux, and macOS packages and publish them as GitHub Release assets.
