# This program handles how the patient is doing day by day:
#   - checkins: what they answer in "Com et trobes avui?" (six sliders from 1 to 100)
#   - predictions: what the forecasting model (forecast.py + risk.py) expects for each day
# The home page uses it for the check-in form, "Estat de demà", the history chart and the streak.

import json
from datetime import date, timedelta
from statistics import mean

from .db import get_db
from .translations import t

FACTORS = ("fatigue", "sleep", "stress", "activity", "impact")  # what the forecasting model uses
QUESTIONS = ("score",) + FACTORS  # in the order the check-in asks them


def validate_checkin(form):
    """Returns (data, errors): {"score": 1-100, "fatigue": 1-100, ...} and field -> message."""
    data, errors = {}, {}
    for name in QUESTIONS:
        value = form.get(name, "")
        if value.isdigit() and 1 <= int(value) <= 100:
            data[name] = int(value)
        else:
            errors[name] = t("err_choose")
    return data, errors


def save_checkin(user_id, day, data):
    """Saves the check-in for `day` (a date). Replaces that day's answers if there were any."""
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO checkins (user_id, date, score, fatigue, sleep, stress, activity, impact)
            VALUES (:user_id, :date, :score, :fatigue, :sleep, :stress, :activity, :impact)
            ON CONFLICT (user_id, date) DO UPDATE SET
                score = excluded.score, fatigue = excluded.fatigue, sleep = excluded.sleep,
                stress = excluded.stress, activity = excluded.activity, impact = excluded.impact
            """,
            {"user_id": user_id, "date": day.isoformat(), **data},
        )


def get_checkin(user_id, day):
    """Returns that day's answers as a dict, or None if the user hasn't filled it in."""
    with get_db() as conn:
        row = conn.execute(
            "SELECT * FROM checkins WHERE user_id = ? AND date = ?", (user_id, day.isoformat())
        ).fetchone()
    return dict(row) if row else None


def get_streak(user_id, today=None):
    """Days in a row with a check-in, counting back from today, or from yesterday while today's
    isn't done yet (the streak isn't lost until the day is over).
    Returns {"days": how many, "today": whether today's is done}."""
    today = today or date.today()
    with get_db() as conn:
        rows = conn.execute(
            "SELECT date FROM checkins WHERE user_id = ? AND date <= ?", (user_id, today.isoformat())
        ).fetchall()
    done = {date.fromisoformat(row["date"]) for row in rows}
    day = today if today in done else today - timedelta(days=1)
    days = 0
    while day in done:
        days += 1
        day -= timedelta(days=1)
    return {"days": days, "today": today in done}


def get_recent_checkins(user_id, before, days=14):
    """Complete check-ins (all five model answers) in the `days` days before `before`, oldest first.
    Each one has its date as a date object."""
    with get_db() as conn:
        rows = conn.execute(
            f"""
            SELECT * FROM checkins
            WHERE user_id = ? AND date >= ? AND date < ?
              AND {" AND ".join(f"{name} IS NOT NULL" for name in FACTORS)}
            ORDER BY date
            """,
            (user_id, (before - timedelta(days=days)).isoformat(), before.isoformat()),
        ).fetchall()
    return [{**dict(row), "date": date.fromisoformat(row["date"])} for row in rows]


def save_prediction(user_id, day, score, risk=None, details=None):
    """Saves how we think the user will feel on `day`: score 0-100, the model's risk 0-100 and
    `details` (its reasons and the weather it used), stored as JSON."""
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO predictions (user_id, date, score, risk, details) VALUES (?, ?, ?, ?, ?)
            ON CONFLICT (user_id, date) DO UPDATE SET
                score = excluded.score, risk = excluded.risk, details = excluded.details
            """,
            (user_id, day.isoformat(), round(score, 1), risk, json.dumps(details) if details else None),
        )


def get_prediction(user_id, day):
    """Returns {"score", "risk", "details"} for `day`, or None if there's no forecast yet."""
    with get_db() as conn:
        row = conn.execute(
            "SELECT score, risk, details FROM predictions WHERE user_id = ? AND date = ?",
            (user_id, day.isoformat()),
        ).fetchone()
    if row is None:
        return None
    return {
        "score": row["score"],
        # Older rows have no risk: work it out from the score (the inverse of forecast.py)
        "risk": row["risk"] if row["risk"] is not None else 100 - row["score"],
        "details": json.loads(row["details"]) if row["details"] else {},
    }


def get_history(user_id, start):
    """One entry per day from `start` (the day the profile was made) until today, oldest first:
    {"date": date, "felt": int or None, "predicted": float or None}."""
    today = date.today()
    start = min(start, today)
    days = (today - start).days + 1
    period = (user_id, start.isoformat(), today.isoformat())
    with get_db() as conn:
        felt = dict(conn.execute(
            "SELECT date, score FROM checkins WHERE user_id = ? AND date BETWEEN ? AND ?", period
        ).fetchall())
        predicted = dict(conn.execute(
            "SELECT date, score FROM predictions WHERE user_id = ? AND date BETWEEN ? AND ?", period
        ).fetchall())
    history = []
    for i in range(days):
        day = start + timedelta(days=i)
        history.append({
            "date": day,
            "felt": felt.get(day.isoformat()),
            "predicted": predicted.get(day.isoformat()),
        })
    return history


def summarize(history):
    """Average score (None when there's no data)."""
    felt = [day["felt"] for day in history if day["felt"] is not None]
    return {"average": mean(felt) if felt else None}
