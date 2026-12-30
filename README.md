# Bulk CIN & LLPIN Checker

A minimal, stateless Django web app for validating Indian Corporate Identification Numbers (21-character CIN) and Limited Liability Partnership Identification Numbers (8-character LLPIN) in bulk. Designed as a clean, trustworthy utility for CAs, lawyers, and business owners.

> **Scope note:** This tool performs **format and syntax validation only**. It does **not** connect to the MCA portal or verify live active, dormant, or struck-off status.

---

## Local Setup (From Zero)

### Windows (PowerShell)

```powershell
mkdir cin-checker
cd cin-checker
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install Django
pip freeze > requirements.txt
django-admin startproject config .
python manage.py startapp checker
```

### macOS / Linux

```bash
mkdir cin-checker && cd cin-checker
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install Django
pip freeze > requirements.txt
django-admin startproject config .
python manage.py startapp checker
```

*(Note: `tzdata` appears in `requirements.txt` when frozen on Windows; running `pip freeze > requirements.txt` on your target OS produces the exact pins for that environment.)*

## Running Tests & Dev Server

No database migrations are needed because this app is completely stateless (`DATABASES = {}`).

```bash
python manage.py test
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

---

## Project Structure

```text
cin-checker/
├── .gitignore
├── README.md
├── manage.py
├── requirements.txt
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── checker/
│   ├── __init__.py
│   ├── apps.py
│   ├── constants.py      # State/UT codes, company types, regexes, limits
│   ├── parser.py         # Pure Python validator (zero Django imports)
│   ├── tests.py          # SimpleTestCase unit & API tests
│   ├── urls.py
│   └── views.py          # GET / and POST /api/check/
├── templates/
│   └── checker/
│       └── index.html
└── static/
    └── checker/
        ├── styles.css
        └── app.js        # Pure vanilla JS (no innerHTML, no libraries)
```

---

## Architecture Decisions

- **Stateless by design:** No models, no migrations, no login/auth, and no user input stored on the server.
- **Zero extra Python dependencies:** Only `Django` is installed (and its standard transitive dependencies).
- **Decoupled parser:** `checker/parser.py` has zero Django imports so validation rules are easy to test, read, and modify live.
- **Security basics:**
  - `DJANGO_SECRET_KEY` is read from the environment (ephemeral key generated only when `DJANGO_DEBUG` is true; raises `ImproperlyConfigured` when false and unset).
  - CSRF protection stays enabled using `{% csrf_token %}` and `X-CSRFToken` in `fetch()`.
  - Frontend builds all DOM rows exclusively with `document.createElement()` and `textContent` (never `innerHTML`).
  - CSV export follows RFC-4180 and neutralizes leading `=`, `+`, `-`, `@`, tab, and carriage return characters to prevent spreadsheet formula injection.
- **Clean JSON error handling:** `POST /api/check/` returns JSON `400`/`405` responses for malformed JSON, invalid shapes, >5,000 non-empty lines, or non-POST requests.

---

## Known Limits

- Does not verify live company/LLP existence, name, directors, or active/struck-off status with MCA.
- Server enforces a hard cap of `5000` non-empty lines per request to prevent timeouts.
- Does not validate Foreign Company Registration Numbers (FCRNs); values matching `F` + digits are flagged as likely FCRNs instead.
- Historical, merged, and updated MCA state codes (`TG`/`TS`, `OR`/`OD`, `UR`/`UT`/`UK`, `CT`/`CG`, `DD`/`DN`, `LA`) and uncommon company type codes (`FLC`, `GAP`, `GAT`) are accepted with comments noting they should be verified against official MCA master lists.
- UI uses system fallbacks for `IBM Plex Sans` and `IBM Plex Mono` with zero external CDN requests; self-hosted `.woff2` files can be added if desired.

---

## PythonAnywhere Deployment Notes

1. **Upload / clone the repo** in a PythonAnywhere Bash console:
   ```bash
   git clone <your-repo-url> ~/cin-checker
   cd ~/cin-checker
   ```
2. **Create a virtualenv and install Django:**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.12 cin-checker-venv
   pip install -r requirements.txt
   ```
3. **Configure Web tab:**
   - Create a **Manual configuration** web app matching your Python version.
   - Set **Virtualenv** to `/home/<username>/.virtualenvs/cin-checker-venv`.
   - Set **Source code** to `/home/<username>/cin-checker`.
4. **Collect static files and map `/static/`:**
   ```bash
   DJANGO_DEBUG=false DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')" python manage.py collectstatic --noinput
   ```
   Under **Static files** in the Web tab, add:
   - URL: `/static/`
   - Directory: `/home/<username>/cin-checker/staticfiles`
5. **Update WSGI configuration file** (set environment variables **before** importing `get_wsgi_application`):
   ```python
   import os
   import sys

   path = "/home/<username>/cin-checker"
   if path not in sys.path:
       sys.path.insert(0, path)

   os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
   os.environ["DJANGO_DEBUG"] = "false"
   os.environ["DJANGO_SECRET_KEY"] = os.environ.get("DJANGO_SECRET_KEY", "")  # Set securely in your host/WSGI env, never commit.
   os.environ["DJANGO_ALLOWED_HOSTS"] = "<username>.pythonanywhere.com"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
   *(Store the actual `DJANGO_SECRET_KEY` value outside Git—for example, loaded from a non-committed `.env` file or PythonAnywhere environment configuration—so it never enters version control.)*
6. **Reload** the web app from the Web tab and verify `/` and `POST /api/check/` over HTTPS.

---

## Interview / Process Note

Keep an `ai-chats/` folder in the repository with exported `.md` logs of any AI-assisted sessions used during development so your reasoning and iterations remain documented.
