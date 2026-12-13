# This program handles the hidden cost calculator: the expenses a patient pays while they wait
# for public support to be approved (from the Streamlit prototype, now saved in the database).

from datetime import date

from .db import get_db
from .translations import t

CATEGORIES = ("terapia", "medicacio", "desplacament", "adaptacio", "cures", "altres")
MAX_AMOUNT = 100_000


def parse_past_date(text, errors, field):
    """A YYYY-MM-DD date that isn't in the future, or None (adding the error to `errors`)."""
    try:
        value = date.fromisoformat(text)
    except ValueError:
        errors[field] = t("err_date_invalid")
        return None
    if value > date.today():
        errors[field] = t("err_date_not_future")
        return None
    return value


def validate_expense(form):
    """Returns (data, errors) for a new expense: date, category and amount in euros."""
    data, errors = {}, {}
    day = parse_past_date(form.get("date", ""), errors, "date")
    if day:
        data["date"] = day.isoformat()

    category = form.get("category", "")
    if category in CATEGORIES:
        data["category"] = category
    else:
        errors["category"] = t("err_choose")

    text = form.get("amount", "").strip().replace(" ", "")
    if "," in text:  # 1.234,56 -> 1234.56 (Catalan and Spanish write decimals with a comma)
        text = text.replace(".", "").replace(",", ".")
    try:
        amount = round(float(text), 2)
    except ValueError:
        amount = 0
    if 0 < amount <= MAX_AMOUNT:
        data["amount"] = amount
    else:
        errors["amount"] = t("err_amount")
    return data, errors


def add_expense(user_id, data):
    with get_db() as conn:
        conn.execute(
            "INSERT INTO expenses (user_id, date, category, amount) VALUES (?, ?, ?, ?)",
            (user_id, data["date"], data["category"], data["amount"]),
        )


def delete_expense(user_id, expense_id):
    """Deletes the expense only if it belongs to this user."""
    with get_db() as conn:
        conn.execute("DELETE FROM expenses WHERE id = ? AND user_id = ?", (expense_id, user_id))


def get_expenses(user_id):
    """All the user's expenses, newest first."""
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM expenses WHERE user_id = ? ORDER BY date DESC, id DESC", (user_id,)
        ).fetchall()
    return [dict(row) for row in rows]


def validate_aid(form):
    """Returns (data, errors) for the support application dates. The decision date is optional."""
    data, errors = {}, {}
    applied = parse_past_date(form.get("applied_on", ""), errors, "applied_on")
    resolved = None
    if form.get("resolved_on", "").strip():
        resolved = parse_past_date(form.get("resolved_on", ""), errors, "resolved_on")
    if applied and resolved and resolved < applied:
        errors["resolved_on"] = t("err_resolved_before")
    if not errors:
        data = {"applied_on": applied.isoformat(), "resolved_on": resolved.isoformat() if resolved else None}
    return data, errors


def save_aid(user_id, data):
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO aid_requests (user_id, applied_on, resolved_on) VALUES (?, ?, ?)
            ON CONFLICT (user_id) DO UPDATE SET
                applied_on = excluded.applied_on, resolved_on = excluded.resolved_on
            """,
            (user_id, data["applied_on"], data["resolved_on"]),
        )


def get_aid(user_id):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM aid_requests WHERE user_id = ?", (user_id,)).fetchone()
    return dict(row) if row else None


def hidden_cost(expenses, aid):
    """What the user paid between applying for support and getting an answer (or today, if they're
    still waiting). Returns None until they've entered the application date."""
    if aid is None:
        return None
    start = aid["applied_on"]
    end = aid["resolved_on"] or date.today().isoformat()
    in_period = [e for e in expenses if start <= e["date"] <= end]
    by_category = {}
    for expense in in_period:
        by_category[expense["category"]] = by_category.get(expense["category"], 0) + expense["amount"]
    return {
        "total": round(sum(e["amount"] for e in in_period), 2),
        "days": (date.fromisoformat(end) - date.fromisoformat(start)).days,
        "waiting": aid["resolved_on"] is None,
        "count": len(in_period),
        # biggest first
        "by_category": sorted(by_category.items(), key=lambda item: item[1], reverse=True),
    }
