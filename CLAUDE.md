# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

"Spendly" is a Flask-based expense tracker built incrementally as a step-by-step learning exercise. Routes and modules are intentionally scaffolded as placeholders (e.g. `"Logout — coming in Step 3"`) and filled in over successive steps rather than built all at once. When asked to implement a route or module, check whether it's currently a placeholder stub in `app.py` or has a scaffold comment (e.g. `database/db.py`) describing what to build, and implement to that spec rather than redesigning the approach.

## Commands

```bash
# activate the existing venv (Windows)
venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# run the dev server (http://localhost:5001)
python app.py

# run tests (pytest + pytest-flask are declared as deps; no tests exist yet)
pytest
```

There is no lint/format tooling configured in this repo.

## Architecture

- **`app.py`** — single Flask application entrypoint. All routes are currently defined directly on the module-level `app` (no blueprints). Implemented routes render Jinja templates from `templates/`; unimplemented routes (`/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`) return placeholder strings marked with the future step number that will implement them.
- **`database/db.py`** — intended to hold `get_db()` (SQLite connection with `row_factory` and foreign keys enabled), `init_db()` (create tables with `CREATE TABLE IF NOT EXISTS`), and `seed_db()` (sample dev data). Not yet implemented — currently just a spec comment. The SQLite file (`expense_tracker.db`) is gitignored and created locally.
- **`templates/`** — Jinja2 templates, all extending `base.html`, which defines the shared nav/footer shell and pulls in `static/css/style.css` and `static/js/main.js` via `url_for`. Page templates use `{% block title %}` / `{% block content %}`.
- **`static/`** — plain CSS/JS, no build step or bundler.

Follow the existing pattern of server-rendered templates + form POSTs (see `register.html` / `login.html`) rather than introducing a JS framework or API layer unless asked.
