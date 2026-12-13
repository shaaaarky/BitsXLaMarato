# This program handles the visits to the doctor: past consultations the patient notes down
# (when, who they saw and what was said), so they have them at hand at the next one,
# and the month calendar that shows the days they had them.

import calendar
from datetime import date, timedelta

from .db import get_db
from .handle_costs import parse_past_date
from .translations import t

# Who they saw. Labels: "visit_<kind>" in translations.py
KINDS = ("neurologia", "capcalera", "infermeria", "fisioterapia", "psicologia", "urgencies", "altres")
MAX_NOTES = 1000


def validate_visit(form):
    """Returns (data, errors) for a new visit: date, who they saw and optional notes."""
    data, errors = {}, {}
    day = parse_past_date(form.get("date", ""), errors, "date")
    if day:
        data["date"] = day.isoformat()

    kind = form.get("kind", "")
    if kind in KINDS:
        data["kind"] = kind
    else:
        errors["kind"] = t("err_choose")

    notes = form.get("notes", "").strip()
    if len(notes) > MAX_NOTES:
        errors["notes"] = t("err_too_long", max=MAX_NOTES)
    data["notes"] = notes or None
    return data, errors


def add_visit(user_id, data):
    with get_db() as conn:
        conn.execute(
            "INSERT INTO visits (user_id, date, kind, notes) VALUES (?, ?, ?, ?)",
            (user_id, data["date"], data["kind"], data["notes"]),
        )


def delete_visit(user_id, visit_id):
    """Deletes the visit only if it belongs to this user."""
    with get_db() as conn:
        conn.execute("DELETE FROM visits WHERE id = ? AND user_id = ?", (visit_id, user_id))


def get_visits(user_id):
    """All the user's visits, newest first."""
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM visits WHERE user_id = ? ORDER BY date DESC, id DESC", (user_id,)
        ).fetchall()
    return [dict(row) for row in rows]


def visit_calendar(visits, month_text=None, today=None):
    """One month for the calendar on the visits page: weeks of 7 days (Monday first), each day
    with the visits on it. month_text is "YYYY-MM" (?mes= in the address); anything else, or a
    future month, shows the current one. prev/next are the months to link to (no next in the future)."""
    today = today or date.today()
    this_month = today.replace(day=1)
    try:
        year, month = (int(part) for part in month_text.split("-"))
        if not 2000 <= year <= today.year:
            raise ValueError
        first = min(date(year, month, 1), this_month)
    except (AttributeError, ValueError):
        first = this_month

    by_day = {}
    for visit in visits:
        by_day.setdefault(visit["date"], []).append(visit)
    weeks = [
        [
            {
                "day": day.day,
                "in_month": day.month == first.month,
                "today": day == today,
                "visits": by_day.get(day.isoformat(), []),
            }
            for day in week
        ]
        for week in calendar.Calendar(firstweekday=calendar.MONDAY).monthdatescalendar(first.year, first.month)
    ]
    next_month = (first + timedelta(days=31)).replace(day=1)
    return {
        "first": first,
        "weeks": weeks,
        "prev": (first - timedelta(days=1)).strftime("%Y-%m"),
        "next": next_month.strftime("%Y-%m") if next_month <= this_month else None,
    }
