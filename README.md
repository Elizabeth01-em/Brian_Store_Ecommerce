 





## Brian Store Project overview

Brian Store is a small e-commerce demo built with Django 5.2.7 and Tailwind.

 It includes:

- Product and Category models
- Simple shopping cart stored in session
- Checkout form that creates an Order and OrderItems
- Admin customizations for Product/Category/Order
- Tailwind-based responsive templates

This repository is intended as a starting point for a small store and can be adapted to add payments, user accounts, and a more robust deployment pipeline.

## Requirements

- Framework: Django 5.2.7
- Frontend: Tailwind CSS (django-tailwind + Tailwind CLI).
   Note: tailwind css link is commented! only applied
    tailwind cdn link in base.html although all the configurations for tailwind css are stated for easy updating just incase.
- Media: Cloudinary via `django-cloudinary-storage`
- Admin: Jazzmin provides a nicer admin UI

- Python 3.10+ (project was developed with modern Python; your environment shows pip available for Python 3.13)
- Node.js and npm (for Tailwind build)
- PostgreSQL (settings expect a PostgreSQL database; you can adapt to SQLite for local testing)

Python dependencies are listed in `requirements.txt`. Frontend build dependencies are in `package.json`.

## Local development (setup & run)

Below are step-by-step instructions separated into two phases: Local development (for day-to-day development) and Production deployment (what to run and what to secure before releasing).

### Local development (fast inner loop)

1. Create and activate a Python virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install Python dependencies:

```powershell
pip install -r requirements.txt
```

3. Install frontend dependencies (Tailwind) — run from the project root. The `theme` app contains its own package.json used by django-tailwind, but running this in the repo root will install the dev dependencies referenced in the root `package.json` as well.

```powershell
npm install
```

4. Configure environment variables

Create a `.env` file in the project root (same directory as `manage.py`) with values for at least the database and SECRET_KEY. Example:

```
SECRET_KEY=replace-with-a-secret
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```



5. Apply migrations and create a superuser:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

6. Start the Tailwind dev watcher (recommended while editing styles/templates):

```powershell
python manage.py tailwind start
```

This runs the Tailwind watcher for the `theme` app and rebuilds CSS on change. On Windows the project sets `NPM_BIN_PATH = 'npm.cmd'` in `brian_store/settings.py` so the management command can find npm.

7. Start Django dev server:

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/store/ for the storefront and http://127.0.0.1:8000/admin/ for the admin interface.

#### Running Django + Tailwind together

You have two common ways to run Django and the Tailwind watcher at the same time while developing:

- Two terminals (recommended):

  Terminal A:
  ```powershell
  python manage.py tailwind start
  ```

  Terminal B:
  ```powershell
  python manage.py runserver
  ```

  The Tailwind watcher rebuilds CSS on file changes while Django serves pages.

- Single-command (if available in your `django-tailwind` version):

  Some setups provide a combined management command (for example `tailwind dev` or `tailwind start` depending on the package version) that will start the watcher and proxy static rebuilds automatically. If your environment supports it, you can try:

  ```powershell
  python manage.py tailwind dev
  ```

  If `tailwind dev` isn't available, fall back to the two-terminal approach above. If you get a `CommandError` or similar then use the split-terminal approach instead.

### Production deployment (build & release)

Production steps focus on building optimized assets, securing secrets, and running a production WSGI server behind a reverse proxy.

1. Make sure environment variables are set on the host (not in `.env` committed to source). Important vars:

- `SECRET_KEY` (strong, unpredictable)
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- `DEBUG=False`
- Set `ALLOWED_HOSTS` to your domain(s) in `brian_store/settings.py` or via env/config

2. Install Python dependencies in a production virtualenv (or use the platform's build environment):

```powershell
pip install -r requirements.txt
```

3. Build Tailwind CSS for production using django-tailwind (this runs the theme's production build):

```powershell
python manage.py tailwind build
```

The command above runs a minified, production-ready Tailwind build. If you prefer to build via npm directly, you can run the `build` script inside the `theme` app or the repository root depending on where the package.json lives.

4. Collect static files into `STATIC_ROOT` so your webserver (or CDN) can serve them:

```powershell
python manage.py collectstatic --noinput
```

5. Apply migrations on the production DB:

```powershell
python manage.py migrate --noinput
```

6. Start the production WSGI server (example using gunicorn):

```powershell
gunicorn brian_store.wsgi:application --bind 0.0.0.0:8000
```

Note: the repository includes a `ShipFile` that demonstrates the basic deploy steps (pip install, migrate, collectstatic) and a gunicorn run command.

7. Use a reverse proxy (nginx) to serve static files, proxy to gunicorn, and terminate TLS. For large scale or managed hosting, consider platforms such as Render, Heroku, or using Docker + a process manager.

Security checklist before going live:

- Ensure `DEBUG=False` and `ALLOWED_HOSTS` is set.
- Use a secure `SECRET_KEY` from environment variables.
- Serve static files from a CDN or configure `nginx` to serve `STATIC_ROOT` and `MEDIA_ROOT`.
- Set up secure DB credentials and firewall rules (Postgres not directly public).
- Consider configuring HTTPS and HSTS headers at the proxy layer.

## Frontend (Tailwind) build

- Styles are assembled from `static/src/input.css` -> `static/css/output.css` by the npm scripts in `package.json`.
- Tailwind is integrated via the `theme` app and `tailwind` package config.

Commands:

```powershell
npm run build   # produce static/css/output.css
npm run watch   # watch for changes during development
```

Make sure the generated `static/css/output.css` is available to Django's static files (the repository already references this file in templates).

Note about commenting out the built CSS link

If you have commented out the `<link href="{% static 'css/output.css' %}" rel="stylesheet">` line in `store/templates/store/base.html`, the browser will not load the compiled Tailwind stylesheet and pages will appear unstyled unless you load Tailwind in another way. Two common approaches:

- Re-enable the compiled CSS (recommended): uncomment the `<link>` tag and rebuild the CSS so your site uses the locally generated stylesheet:

```powershell
# one-time production build
python manage.py tailwind build
# or for development (auto-rebuild)
python manage.py tailwind start
```

- Use the Tailwind CDN for quick prototyping only: add this script into the `<head>` of your templates to load Tailwind from the CDN:

```html
<script src="https://cdn.tailwindcss.com"></script>
```

The CDN approach is fine for small experiments, but it is not recommended for production because it:

- May not include your `tailwind.config.js` customizations unless you inline them through the CDN script.
- Adds external network dependency and can impact performance or availability.

Prefer keeping the compiled `output.css` for consistent local development and production builds.

### Django-Tailwind integration

- This project uses `django-tailwind` (a Django app wrapper for Tailwind) via the `theme` app. The official usage guide is here: https://django-tailwind.readthedocs.io/en/latest/usage.html

- Development workflow (recommended):

  1. Install the tailwind app dependencies and build tools (already done via `npm install` inside the `theme` app directory by the `tailwind` management commands). On Windows the project sets `NPM_BIN_PATH = 'npm.cmd'` in `brian_store/settings.py` so `manage.py tailwind` commands will work with PowerShell/Windows.

  2. Run Tailwind in watch/development mode so CSS is rebuilt automatically while you edit templates/styles:

```powershell
# inside the project root
python manage.py tailwind start
```

  This will run the tailwind dev server and rebuild CSS when files change. The `theme` app uses its own `src/styles.css` and outputs to `theme/../static/css/dist/styles.css` (see the theme package.json). Templates load CSS either by the `{% tailwind_css %}` template tag (from `django-tailwind`) or by the static `output.css` path used in `store/base.html`.

- One-off build (production-ready CSS):

```powershell
python manage.py tailwind build
```

This runs a production Tailwind build (minified CSS). After building, run Django's `collectstatic` to gather the generated CSS into `STATIC_ROOT` for serving in production:

```powershell
python manage.py collectstatic --noinput
```

- Template usage:

  - During development, templates can include Tailwind CSS via the `{% tailwind_css %}` tag (this is present in `theme/templates/base.html`). For the `store` templates the repo references the prebuilt static CSS `static/css/output.css`.

- Notes and troubleshooting:

  - If you see `ModuleNotFoundError: No module named 'tailwind'` when running `manage.py` commands, install the package into your virtualenv: `pip install django-tailwind` (I installed this earlier while verifying).
  - Browserslist warnings may show during builds: run `npx update-browserslist-db@latest` in the theme directory to update caniuse-lite data.
  - On Windows, ensure `NPM_BIN_PATH = 'npm.cmd'` is set (already set in `brian_store/settings.py`) so the tailwind management commands can find npm.

## Database & migrations

- The app uses Django models in `store/models.py`. Basic migrations exist in `store/migrations/`.
- To initialize or update the schema:

```powershell
python manage.py makemigrations
python manage.py migrate
```

If using PostgreSQL, ensure the database and user exist and credentials are in `.env`.

## Static & media files

- Static files are served from `STATICFILES_DIRS = [static/]` during development. For production, run:

```powershell
python manage.py collectstatic --noinput
```

- User-uploaded files (product/category images) are written to `media/` and served during development when `DEBUG=True` via URL patterns.




## Deployment notes

- The repository contains a `build_files.sh` showing a simple deploy script (pip install, migrations, collectstatic)  run command. Example:

```yaml
|
  pip3 install -r requirements.txt
  python3 manage.py collectstatic
  python3 manage.py migrate


- For production:
  - Set `DEBUG=False` and configure `ALLOWED_HOSTS`.
  - Use a secure `SECRET_KEY` from an environment variable.
.
  

## Project structure (high level)

- `manage.py` — Django management entrypoint
- `requirements.txt` — Python dependencies
- `package.json` — Tailwind build scripts & dev deps
- `brian_store/` — Django project settings & wsgi/asgi
- `store/` — main app (models, views, templates, cart, admin)
- `theme/` — Tailwind theme app used by django-tailwind
- `static/` — static files & generated CSS
- `media/` — user-uploaded images (categories/products)

## Features

- Product listing and categories
- Product detail pages with WhatsApp group CTA in template
- Session-based shopping cart with update/remove
- Checkout form that saves Order and OrderItem records
- Admin interface for managing models

## Common commands

- Start dev server: `python manage.py runserver`
- Create superuser: `python manage.py createsuperuser`
- Migrate DB: `python manage.py migrate`
- Collect static (production): `python manage.py collectstatic --noinput`
- Build Tailwind CSS: `npm run build`



