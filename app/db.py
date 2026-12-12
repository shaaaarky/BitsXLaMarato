# This part handles 
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "main.db"

@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets you do user["username"]
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite ignores REFERENCES without this
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()

# 
def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)  # app/data/ isn't in git when empty
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                email      TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)
        # Personal details, filled in right after creating the account (one row per user)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS profiles (
                user_id        INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
                nom            TEXT NOT NULL,
                cognoms        TEXT NOT NULL,
                dni            TEXT UNIQUE NOT NULL,  -- uppercase, no spaces: 12345678Z
                telefon        TEXT NOT NULL,         -- 9 digits: 612345678
                data_naixement TEXT NOT NULL,         -- YYYY-MM-DD
                sexe           TEXT NOT NULL CHECK (sexe IN ('dona', 'home', 'altre', 'no_ho_dic'))
            )
        """)
        # How the patient says they felt each day (0 = very bad, 10 = very good)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS checkins (
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                date    TEXT NOT NULL,  -- YYYY-MM-DD
                score   INTEGER NOT NULL CHECK (score BETWEEN 0 AND 10),
                PRIMARY KEY (user_id, date)
            )
        """)
        # How the forecasting algorithm thinks they'll feel that day (same 0-10 scale)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                date    TEXT NOT NULL,  -- YYYY-MM-DD
                score   REAL NOT NULL CHECK (score BETWEEN 0 AND 10),
                PRIMARY KEY (user_id, date)
            )
        """)
