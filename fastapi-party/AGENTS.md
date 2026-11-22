# App-specific guidance

This file applies to work inside `fastapi-party/`.

## Models and persistence

- Keep SQLModel data shapes together in `party_app/models.py`. Existing resources use a `*Base` model for shared fields, a `table=True` model for persistence, and a `*Form` model for submitted form data.
- Preserve the `Party`/`Gift`/`Guest` foreign-key and relationship mappings when changing related models.
- Obtain database sessions through `get_session` in `party_app/dependency.py`; the SQLite engine is centralized in `db.py`.
- When changing persisted fields or relationships, keep the Alembic revision history under `alembic/versions/` consistent with the SQLModel metadata loaded by `alembic/env.py`.
- The initial-data loader deletes all rows from the model tables before loading JSON. Do not run it against data that must be preserved.

## Templates and browser assets

- Reuse the shared `Jinja2Templates` dependency (`Templates`) from `party_app/dependency.py` for template-rendering routes.
- The app exposes `party_app/static/` using the `static` mount name. Reference these files with `url_for('static', path='...')` in Jinja templates.
- Keep the Tailwind source in `party_app/static/src/input.css` and the stylesheet reference in the base template aligned with `party_app/static/css/output.css`. Use `npm run tailwind:build` to generate the minified stylesheet and `npm run tailwind:dev` during development; the CLI and Tailwind packages are pinned in `package.json`.
- HTMX is currently served as a local static asset from `party_app/static/js/htmx.min.js`.

## Tooling

- The supported Python range is declared in `pyproject.toml`; `.python-version` selects the local interpreter.
- Run project commands from this directory so `uv` uses this subproject's `pyproject.toml` and `uv.lock`.
- Run the CSS npm scripts from this directory so their relative input and output paths resolve correctly.
- Pytest, Ruff, and Black are development dependencies. There are currently no test files; use pytest node IDs to run individual tests when tests are added.

