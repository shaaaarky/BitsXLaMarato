# Fills an account with ~5 weeks of MADE-UP check-ins, then runs the real forecasting model
# (forecast.py + risk.py) with the real past weather, so the home page has something to show.
#
#   flask --app app demo-data anna@exemple.cat

import math
import random
from datetime import date, timedelta

import click

from .db import get_db
from .forecast import predict_day
from .handle_status import save_checkin
from .weather import get_daily_weather

DAYS = 37  # about five weeks of made-up history


def _clamp(value, lowest, highest):
    return max(lowest, min(highest, round(value)))


@click.command("demo-data")
@click.argument("email")
def demo_data_command(email):
    """Adds made-up check-ins (and real-model forecasts) for the account with this EMAIL."""
    with get_db() as conn:
        user = conn.execute(
            "SELECT id FROM users WHERE email = ?", (email.strip().lower(),)
        ).fetchone()
    if user is None:
        raise click.ClickException(f"There's no account with the email {email}")
    user_id = user["id"]

    rng = random.Random(user_id)  # same data every time for the same account
    today = date.today()
    for days_ago in range(DAYS - 1, -1, -1):
        if rng.random() < 0.1:
            continue  # some days the patient forgets to fill it in
        # A made-up "how good is the day" (1-100) that goes up and down over the weeks
        mood = 58 + 26 * math.sin(days_ago / 4.5) + rng.uniform(-8, 8)
        save_checkin(user_id, today - timedelta(days=days_ago), {
            "score": _clamp(mood, 1, 100),
            "fatigue": _clamp(112 - mood + rng.uniform(-15, 15), 1, 100),
            "sleep": _clamp(mood + rng.uniform(-15, 15), 1, 100),
            "stress": _clamp(95 - mood * 0.8 + rng.uniform(-15, 15), 1, 100),
            "activity": _clamp(rng.uniform(25, 85), 1, 100),
            "impact": _clamp(112 - mood + rng.uniform(-15, 15), 1, 100),
        })
    # The history starts when the profile was made, so pretend it was made when the data starts
    with get_db() as conn:
        conn.execute(
            "UPDATE profiles SET created_on = ? WHERE user_id = ?",
            ((today - timedelta(days=DAYS - 1)).isoformat(), user_id),
        )
    click.echo(f"Made-up check-ins added for {email}.")

    weather = get_daily_weather(past_days=DAYS + 1)
    if weather is None:
        click.echo("Couldn't reach Open-Meteo, so no forecasts were made. Try again later.")
        return
    made = sum(
        predict_day(user_id, today - timedelta(days=days_ago), weather) == "ok"
        for days_ago in range(DAYS - 1, -2, -1)  # the first day ... tomorrow
    )
    click.echo(f"Forecasts made with the real model and the real weather: {made} days.")
