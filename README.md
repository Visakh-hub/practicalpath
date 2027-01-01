# PracticalPath — Flask + PostgreSQL starter

This package contains the PracticalPath frontend and a Flask/PostgreSQL backend starter.

## Important
The supplied frontend JavaScript is the original browser-demo frontend. It still uses browser localStorage for its existing UI flows; the Flask API is included separately and is **not yet wired into every frontend screen**. The API endpoints below are ready for integration. Do not use browser-demo login for real student accounts.

## Run locally

Requirements: Python 3.10+ and Docker Desktop (or another PostgreSQL 15+ server).

1. Extract this folder and open a terminal inside it.
2. Create and activate a virtual environment:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install packages: `pip install -r requirements.txt`
4. Start PostgreSQL: `docker compose up -d db`
5. Copy `.env.example` to `.env` and replace `SECRET_KEY` with a long random value.
6. Create starter data: `python seed.py`
7. Start the app: `python run.py`
8. Open `http://127.0.0.1:5000`

## API routes
- `POST /api/register` — create student account
- `POST /api/login` — log in
- `POST /api/logout` — log out
- `GET /api/me` — current student
- `GET /api/fields` — technical fields
- `GET /api/activities` — practical activities
- `GET /api/projects` — project library
- `POST /api/activities/<id>/complete` — mark activity complete (login required)
- `GET /api/dashboard` — student counts (login required)
- `POST /api/projects/<id>/submissions` — submit repository URL and/or evidence file (login required)
- `GET /api/submissions/<id>/download` — download own evidence (login required)

## Security notes
Passwords are hashed; Flask-Login sessions use HttpOnly/SameSite cookies; Flask-WTF CSRF protection is enabled. Uploaded files are stored outside the public static directory, randomized on disk, limited to 10 MB, and only the owning student can download them. For production, use HTTPS and set `COOKIE_SECURE=1`, a managed PostgreSQL database, strong secrets, backups, rate limiting, email verification, password reset, malware scanning, and moderation/admin tools.

## GitHub Pages
GitHub Pages can host only the static frontend. It cannot run Flask or PostgreSQL. For a real multi-user version, deploy this Flask app and database to backend hosting, then point the frontend at the deployed API. This package is a local starter and has not been deployed.
