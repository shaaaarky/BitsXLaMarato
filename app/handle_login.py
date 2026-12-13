# This program handles the accounts: creating them, logging in and the account settings
# (email notifications, deactivating and deleting the account).
# It also hashes the inputted password for an extra layer of security.
# It uses the functionality from the db.py program.

import sqlite3
from datetime import date

from werkzeug.security import check_password_hash, generate_password_hash
from .db import get_db
from .handle_profile import save_profile
from .translations import t

def validate_login_details(form):
    """Email and password of a new account. Returns (email, password, errors)."""
    email = form.get("email", "").strip().lower()
    password = form.get("password", "")
    errors = {}
    if "@" not in email or len(email) > 254:
        errors["email"] = t("flash_bad_email")
    elif email_taken(email):
        errors["email"] = t("flash_email_taken")
    if len(password) < 8:
        errors["password"] = t("flash_short_password")
    return email, password, errors

def email_taken(email):
    with get_db() as conn:
        return conn.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone() is not None

def create_account(email, password, profile):
    """Creates the user and their profile together, so there's never an account without
    its details. Returns the new user's id, or None if the email is already registered."""
    try:
        with get_db() as conn:
            cursor = conn.execute(
                "INSERT INTO users (email, password_hash) VALUES (?, ?)",
                (email, generate_password_hash(password)),
            )
            save_profile(cursor.lastrowid, profile, conn)
    except sqlite3.IntegrityError:
        return None
    return cursor.lastrowid

def get_user(user_id):
    """Returns the user row, or None if it doesn't exist."""
    with get_db() as conn:
        return conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

def check_login(email, password):
    """Returns the user row if the credentials are right, None otherwise."""
    with get_db() as conn:
        user = conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        ).fetchone()
    if user and check_password_hash(user["password_hash"], password):
        return user
    return None

def check_password(user, password):
    return check_password_hash(user["password_hash"], password)

# ---- Settings ----

def set_email_notifications(user_id, on):
    with get_db() as conn:
        conn.execute("UPDATE users SET email_notifications = ? WHERE id = ?", (int(on), user_id))

def set_deactivated(user_id, deactivated):
    """Deactivated accounts keep all their data; logging in again turns them back on."""
    with get_db() as conn:
        conn.execute(
            "UPDATE users SET deactivated_on = ? WHERE id = ?",
            (date.today().isoformat() if deactivated else None, user_id),
        )

def delete_user(user_id):
    """Deletes the account and, through ON DELETE CASCADE, everything that belongs to it."""
    with get_db() as conn:
        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
