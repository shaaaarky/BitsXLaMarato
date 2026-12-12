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
        # The daily check-in: how the patient felt overall (0 = very bad, 10 = very good)
        # and the five things the forecasting model uses (1 to 5)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS checkins (
                user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                date     TEXT NOT NULL,  -- YYYY-MM-DD
                score    INTEGER NOT NULL CHECK (score BETWEEN 0 AND 10),
                fatigue  INTEGER CHECK (fatigue BETWEEN 1 AND 5),
                sleep    INTEGER CHECK (sleep BETWEEN 1 AND 5),     -- 1 = very badly, 5 = very well
                stress   INTEGER CHECK (stress BETWEEN 1 AND 5),
                activity INTEGER CHECK (activity BETWEEN 1 AND 5),
                impact   INTEGER CHECK (impact BETWEEN 1 AND 5),    -- how much symptoms affected the day
                PRIMARY KEY (user_id, date)
            )
        """)
        add_missing_columns(conn, "checkins", {
            name: f"INTEGER CHECK ({name} BETWEEN 1 AND 5)"
            for name in ("fatigue", "sleep", "stress", "activity", "impact")
        })
        # The forecast for each day: how we think they'll feel (0-10, to compare with the
        # check-in), the model's risk (0-100) and its reasons and weather, as JSON
        conn.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                date    TEXT NOT NULL,  -- YYYY-MM-DD
                score   REAL NOT NULL CHECK (score BETWEEN 0 AND 10),
                risk    REAL CHECK (risk BETWEEN 0 AND 100),
                details TEXT,
                PRIMARY KEY (user_id, date)
            )
        """)
        add_missing_columns(conn, "predictions", {
            "risk": "REAL CHECK (risk BETWEEN 0 AND 100)",
            "details": "TEXT",
        })
        # Hidden cost calculator: expenses paid while waiting for public support...
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                date     TEXT NOT NULL,  -- YYYY-MM-DD
                category TEXT NOT NULL,  -- one of handle_costs.CATEGORIES
                amount   REAL NOT NULL CHECK (amount > 0)
            )
        """)
        # ...and when they applied for it and when it was decided (NULL = still waiting)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS aid_requests (
                user_id     INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
                applied_on  TEXT NOT NULL,  -- YYYY-MM-DD
                resolved_on TEXT            -- YYYY-MM-DD
            )
        """)


def add_missing_columns(conn, table, columns):
    """Adds columns that were created after the table (CREATE TABLE IF NOT EXISTS doesn't)."""
    existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}
    for name, definition in columns.items():
        if name not in existing:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {definition}")
