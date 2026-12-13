# This part handles 
import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "main.db"
# 2: check-in answers and forecasts on a 1-100 scale (they were 0-10 and 1-5)
# 3: profiles remember the day they were created (the history starts there)
# 4: profiles no longer ask for the DNI
# 5: users can turn on email notifications and deactivate their account
SCHEMA_VERSION = 5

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
                password_hash TEXT NOT NULL,
                email_notifications INTEGER NOT NULL DEFAULT 0,  -- 1 = wants emails (Settings)
                deactivated_on TEXT                              -- YYYY-MM-DD; NULL = active
            )
        """)
        create_profiles_table(conn)
        version = conn.execute("PRAGMA user_version").fetchone()[0]
        # Databases made before the check-in used sliders have answers on 0-10 and 1-5
        if version < 2 and table_exists(conn, "checkins"):
            convert_to_100_scale(conn)
        create_daily_tables(conn)
        if version < 3:
            add_profile_start_date(conn)
        if version < 4:
            remove_dni(conn)
        if version < 5:
            add_account_settings(conn)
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
        # Visits to the doctor the patient notes down (Visites mèdiques)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS visits (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                date    TEXT NOT NULL,  -- YYYY-MM-DD
                kind    TEXT NOT NULL,  -- who they saw: one of handle_visits.KINDS
                notes   TEXT            -- what was said, treatment changes... (optional)
            )
        """)
        conn.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")


def create_profiles_table(conn):
    # Personal details, filled in right after creating the account (one row per user)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            user_id        INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
            nom            TEXT NOT NULL,
            cognoms        TEXT NOT NULL,
            telefon        TEXT NOT NULL,         -- 9 digits: 612345678
            data_naixement TEXT NOT NULL,         -- YYYY-MM-DD
            sexe           TEXT NOT NULL CHECK (sexe IN ('dona', 'home', 'altre', 'no_ho_dic')),
            created_on     TEXT                   -- YYYY-MM-DD, when it was first filled in
        )
    """)


def create_daily_tables(conn):
    # The daily check-in: six answers from 1 to 100 (the sliders). "score" is how the patient
    # felt overall (1 = very bad, 100 = very good); the other five feed the forecasting model.
    conn.execute("""
        CREATE TABLE IF NOT EXISTS checkins (
            user_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            date     TEXT NOT NULL,  -- YYYY-MM-DD
            score    INTEGER NOT NULL CHECK (score BETWEEN 1 AND 100),
            fatigue  INTEGER CHECK (fatigue BETWEEN 1 AND 100),
            sleep    INTEGER CHECK (sleep BETWEEN 1 AND 100),     -- 1 = very badly, 100 = very well
            stress   INTEGER CHECK (stress BETWEEN 1 AND 100),
            activity INTEGER CHECK (activity BETWEEN 1 AND 100),
            impact   INTEGER CHECK (impact BETWEEN 1 AND 100),    -- how much symptoms affected the day
            PRIMARY KEY (user_id, date)
        )
    """)
    # The forecast for each day: how we think they'll feel (0-100, to compare with the
    # check-in), the model's risk (0-100) and its reasons and weather, as JSON
    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            date    TEXT NOT NULL,  -- YYYY-MM-DD
            score   REAL NOT NULL CHECK (score BETWEEN 0 AND 100),
            risk    REAL CHECK (risk BETWEEN 0 AND 100),
            details TEXT,
            PRIMARY KEY (user_id, date)
        )
    """)


def add_profile_start_date(conn):
    """Profiles made before we saved their date get the day of their first check-in (or today)."""
    if "created_on" not in {row["name"] for row in conn.execute("PRAGMA table_info(profiles)")}:
        conn.execute("ALTER TABLE profiles ADD COLUMN created_on TEXT")
    conn.execute("""
        UPDATE profiles SET created_on = COALESCE(
            (SELECT MIN(date) FROM checkins WHERE checkins.user_id = profiles.user_id),
            date('now', 'localtime')
        )
        WHERE created_on IS NULL
    """)


def add_account_settings(conn):
    """Users made before Settings existed get notifications off and an active account."""
    columns = {row["name"] for row in conn.execute("PRAGMA table_info(users)")}
    if "email_notifications" not in columns:
        conn.execute("ALTER TABLE users ADD COLUMN email_notifications INTEGER NOT NULL DEFAULT 0")
    if "deactivated_on" not in columns:
        conn.execute("ALTER TABLE users ADD COLUMN deactivated_on TEXT")


def remove_dni(conn):
    """Rebuilds profiles without the dni column (SQLite can't drop a UNIQUE column)."""
    if "dni" not in {row["name"] for row in conn.execute("PRAGMA table_info(profiles)")}:
        return
    conn.execute("ALTER TABLE profiles RENAME TO old_profiles")
    create_profiles_table(conn)
    conn.execute("""
        INSERT INTO profiles (user_id, nom, cognoms, telefon, data_naixement, sexe, created_on)
        SELECT user_id, nom, cognoms, telefon, data_naixement, sexe, created_on FROM old_profiles
    """)
    conn.execute("DROP TABLE old_profiles")


def table_exists(conn, table):
    return conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)
    ).fetchone() is not None


def convert_to_100_scale(conn):
    """Rebuilds checkins and predictions with the 1-100 scale, converting what was there:
    overall score and forecasts 0-10 -> x10, the five 1-5 answers -> 1-100."""
    def columns(table):
        return {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}

    conn.execute("ALTER TABLE checkins RENAME TO old_checkins")
    if table_exists(conn, "predictions"):
        conn.execute("ALTER TABLE predictions RENAME TO old_predictions")
    create_daily_tables(conn)

    old = columns("old_checkins")
    factors = [
        f"ROUND(1 + ({name} - 1) * 99.0 / 4)" if name in old else "NULL"
        for name in ("fatigue", "sleep", "stress", "activity", "impact")
    ]
    conn.execute(f"""
        INSERT INTO checkins (user_id, date, score, fatigue, sleep, stress, activity, impact)
        SELECT user_id, date, MAX(1, score * 10), {", ".join(factors)} FROM old_checkins
    """)
    conn.execute("DROP TABLE old_checkins")

    if table_exists(conn, "old_predictions"):
        old = columns("old_predictions")
        risk = "risk" if "risk" in old else "NULL"
        details = "details" if "details" in old else "NULL"
        conn.execute(f"""
            INSERT INTO predictions (user_id, date, score, risk, details)
            SELECT user_id, date, score * 10, {risk}, {details} FROM old_predictions
        """)
        conn.execute("DROP TABLE old_predictions")
