# This program handles how the patient is doing day by day:
#   - checkins: how they say they felt (0 = very bad, 10 = very good)
#   - predictions: how the forecasting algorithm thinks they'll feel (same scale)
# The home page uses it for "Estat de demà" and for the history chart.

from datetime import date, timedelta
from statistics import mean

from .db import get_db

HISTORY_DAYS = 30


def save_checkin(user_id, day, score):
    """Saves how the user felt on `day` (a date), from 0 to 10. Replaces that day's value."""
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO checkins (user_id, date, score) VALUES (?, ?, ?)
            ON CONFLICT (user_id, date) DO UPDATE SET score = excluded.score
            """,
            (user_id, day.isoformat(), score),
        )


def get_checkin(user_id, day):
    """Returns how the user said they felt on `day`, or None if they haven't said."""
    with get_db() as conn:
        row = conn.execute(
            "SELECT score FROM checkins WHERE user_id = ? AND date = ?",
            (user_id, day.isoformat()),
        ).fetchone()
    return row["score"] if row else None


def save_prediction(user_id, day, score):
    """Saves how we think the user will feel on `day` (a date), from 0 to 10.

    This is where the forecasting algorithm plugs in. When it has a result, it calls e.g.
        save_prediction(user_id, date.today() + timedelta(days=1), 6.5)
    """
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO predictions (user_id, date, score) VALUES (?, ?, ?)
            ON CONFLICT (user_id, date) DO UPDATE SET score = excluded.score
            """,
            (user_id, day.isoformat(), round(score, 1)),
        )


def get_prediction(user_id, day):
    """Returns the predicted score for `day`, or None if there's no forecast yet."""
    with get_db() as conn:
        row = conn.execute(
            "SELECT score FROM predictions WHERE user_id = ? AND date = ?",
            (user_id, day.isoformat()),
        ).fetchone()
    return row["score"] if row else None


def status_level(score):
    """Turns a predicted score into "good", "fair" or "hard" (change the limits here)."""
    if score >= 7:
        return "good"
    if score >= 4:
        return "fair"
    return "hard"


def get_history(user_id, days=HISTORY_DAYS):
    """One entry per day for the last `days` days, oldest first, ending today:
    {"date": date, "felt": int or None, "predicted": float or None}."""
    today = date.today()
    start = today - timedelta(days=days - 1)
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
    """Average score and average gap between forecast and reality (None when there's no data)."""
    felt = [day["felt"] for day in history if day["felt"] is not None]
    gaps = [
        abs(day["felt"] - day["predicted"])
        for day in history
        if day["felt"] is not None and day["predicted"] is not None
    ]
    return {
        "average": mean(felt) if felt else None,
        "gap": mean(gaps) if gaps else None,
    }
