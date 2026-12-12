# This program handles the login for the user. 
# It also hashes the inputted password for an extra layer of security.
# It uses the functionality from the db.py program.

import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash
from .db import get_db

def create_user(email, password):
    """Returns the new user's id, or None if the email is already registered."""
    try:
        with get_db() as conn:
            cursor = conn.execute(
                "INSERT INTO users (email, password_hash) VALUES (?, ?)",
                (email, generate_password_hash(password)),
            )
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
