# Copilot instructions

These instructions apply to the `fastapi-party/` Python application. Run the commands below from this directory.

## Project architecture

- The app is created in `party_app/main.py`; it currently mounts the app's static directory at `/party_app/static`.
- `party_app/dependency.py` provides the shared Jinja2 template environment and a SQLModel session dependency. `party_app/templates/base.html` is the shared page shell.
- `db.py` creates the SQLite engine for `database.db`. SQLModel entities and their relationships are in `party_app/models.py`; Alembic reads their metadata from `alembic/env.py`, with revisions under `alembic/versions/`.
- Initial party, gift, and guest data is stored in `party_app/initial_data/`. The loader clears the existing tables before loading those JSON files; use it only with a disposable database.
- Browser assets are served from `party_app/static/`. The base template references `css/output.css` and the local HTMX script. Tailwind source styles are in `party_app/static/src/input.css`.
- Course material for the wider repository is in the parent `../docs/` directory; the application and its dependencies are defined here.

## Commands

Install the locked dependencies, including development tools:

```bash
uv sync --group dev
```

Run the app:

```bash
uv run uvicorn party_app.main:app --reload
```

Run tests, including one test by node ID:

```bash
uv run pytest
uv run pytest path/to/test_file.py::test_name
```

No test files are currently present. Python lint and format checks use the settings in `pyproject.toml`:

```bash
uv run ruff check .
uv run black --check .
```

Build a minified Tailwind stylesheet or watch it during development:

```bash
npm run tailwind:build
npm run tailwind:dev
```

The pinned Tailwind CSS and CLI dependencies are in `package.json`; install them with `npm install` before running these scripts.

