# Cybersecurity Student Portfolio — Python Flask + MySQL

## Run on Windows
1. Install Python 3.10+ and MySQL. XAMPP can provide MariaDB/MySQL-compatible database service; start MySQL in XAMPP. Apache is not needed for Flask.
2. Open this folder in VS Code, then Terminal → New Terminal.
3. Create a virtual environment: `py -m venv .venv`
4. Activate in PowerShell: `.venv\\Scripts\\Activate.ps1`
   If blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again.
   In Command Prompt use `.venv\\Scripts\\activate.bat`.
5. Install dependencies: `py -m pip install -r requirements.txt`
6. Open `http://localhost/phpmyadmin`, choose Import, select `database.sql`, and click Go.
7. Default local DB settings are in `database.py`: host 127.0.0.1, port 3306, database cyber_portfolio, user root, blank password. If your database has a password, set environment variable `DB_PASSWORD`.
8. Start: `py app.py`
9. Visit `http://127.0.0.1:5000`.

## Verify database
Submit a test message using Contact. In phpMyAdmin open cyber_portfolio → messages → Browse. The test message should appear.

## Customize
Edit `templates/index.html` to update name, email, education, skills and project descriptions. Keep claims accurate.

## GitHub
Do not commit passwords, .env files, secret keys or real visitor data. `.gitignore` excludes common local files.

## Hosting
Use a provider that supports Python WSGI applications and a MySQL-compatible database. Configure DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD and SECRET_KEY as environment variables in the hosting dashboard. Use a production WSGI server such as `gunicorn app:app`; do not use Flask's debug server in production. GitHub Pages cannot run Flask.
