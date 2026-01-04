# Number Guessing Game (Flask + SQLite + Tailwind)

Simple Flask app where the server chooses a number between 1 and 100. Players guess; the app tracks attempts and lets players save their score to a SQLite leaderboard.

## Run locally

1. Create and activate a virtualenv (recommended)

   python -m venv .venv
   .\.venv\Scripts\activate

2. Install dependencies

   pip install -r requirements.txt

3. Run the app

   set FLASK_APP=app.py
   set FLASK_ENV=development
   flask run

Open http://127.0.0.1:5000 in your browser.

## Notes
- Tailwind is used via CDN for quick styling (development only).
- The database file `db.sqlite3` is created automatically on first run.
