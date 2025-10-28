# Library Management System (Django)

A simple Library Management System built with Django. It supports Books, Research Papers, and PYQs, with filtering, member dashboard, and a glassmorphism UI.

## Prerequisites
- Python 3.10+ recommended
- pip
- MySQL Server (for development/production DB)
- MySQL client/headers for building mysqlclient (see notes below)

If you don’t have MySQL available, you can still run the app by pointing the database to a local MySQL instance or adapting settings to SQLite (see tip under Troubleshooting).

## Quickstart

### 1) Clone and enter the project
```bash
# via HTTPS
git clone <your-repo-url>.git
cd "dbms project"
```

### 2) Create a virtual environment
- Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
- macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies
```bash
pip install django python-dotenv mysqlclient
```

If mysqlclient fails to install, see the Troubleshooting section.

### 4) Configure environment variables
Create a `.env` file in the project root (same folder as `manage.py`) with:
```env
# Django
DJANGO_SECRET_KEY=dev-insecure-key-change-me
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost

# MySQL
MYSQL_DATABASE=libraryms
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
```
Adjust values to your local MySQL credentials.

### 5) Create database schema
```bash
python manage.py migrate
```

### 6) Seed demo data (optional)
```bash
python manage.py seed_demo
```

### 7) Create an admin user (optional but recommended)
```bash
python manage.py createsuperuser
```

### 8) Run the development server
```bash
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser.

## Features
- Catalog with filters for Books, Research Papers, and PYQs
- Member dashboard with borrow/return and fines
- Simple request and feedback forms
- Glassmorphism UI and hovering, cursor-follow book tooltips

## Useful URLs
- Home: `/`
- Catalog: `/catalog/`
- Member Dashboard: `/member/` (requires login)
- Admin: `/admin/`

## Troubleshooting

- Page doesn’t open on 0.0.0.0: Use http://127.0.0.1:8000/ or http://localhost:8000/
- Host header blocked: Add your host/IP to `DJANGO_ALLOWED_HOSTS` in `.env`, e.g. `127.0.0.1,localhost,192.168.1.15`
- Windows Firewall: Allow Python when prompted or add an inbound rule for the Python executable
- Installing mysqlclient:
  - Windows: Install MySQL Server and MySQL Connector/C (or MySQL client libs), then:
    ```powershell
    pip install mysqlclient
    ```
    If still failing, use prebuilt wheels or consider using WSL.
  - macOS:
    ```bash
    brew install mysql
    export LDFLAGS="-L/opt/homebrew/opt/mysql/lib"
    export CPPFLAGS="-I/opt/homebrew/opt/mysql/include"
    pip install mysqlclient
    ```
  - Linux (Debian/Ubuntu):
    ```bash
    sudo apt update
    sudo apt install python3-dev default-libmysqlclient-dev build-essential
    pip install mysqlclient
    ```
- Prefer SQLite for quick local run (optional): Edit `libraryms/settings.py` database `ENGINE` to `django.db.backends.sqlite3` and set `NAME` to `BASE_DIR / 'db.sqlite3'`. Then re-run `migrate`.

## Project structure (high-level)
```
accounts/            # Auth-related URLs, views, models
catalog/             # Core domain: books, research papers, pyqs
libraryms/           # Project settings/urls/wsgi/asgi
static/              # Global styles and scripts
templates/           # HTML templates (base, catalog, accounts)
manage.py            # Django management entrypoint
```

## License
Add your chosen license here (e.g., MIT).
