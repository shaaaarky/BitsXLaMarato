# Fills an account with 30 days of MADE-UP check-ins and forecasts, plus tomorrow's
# forecast, so you can see the home page before the real data and algorithm exist.
#
#   flask --app app demo-data anna@exemple.cat
#
# It doesn't predict anything: the "forecast" is just the made-up score plus noise.

import math
import random
from datetime import date, timedelta

import click

from .db import get_db
from .handle_status import HISTORY_DAYS, save_checkin, save_prediction


@click.command("demo-data")
@click.argument("email")
def demo_data_command(email):
    """Adds made-up history for the account with this EMAIL."""
    with get_db() as conn:
        user = conn.execute(
            "SELECT id FROM users WHERE email = ?", (email.strip().lower(),)
        ).fetchone()
    if user is None:
        raise click.ClickException(f"There's no account with the email {email}")

    rng = random.Random(user["id"])  # same data every time for the same account
    today = date.today()
    for days_ago in range(HISTORY_DAYS - 1, -2, -1):  # 29 days ago ... tomorrow
        day = today - timedelta(days=days_ago)
        true_score = 6.5 + 2.2 * math.sin(days_ago / 4.5) + rng.uniform(-0.8, 0.8)
        forecast = min(10, max(0, true_score + rng.uniform(-1.3, 1.3)))
        save_prediction(user["id"], day, round(forecast * 2) / 2)
        if days_ago >= 0 and rng.random() > 0.1:  # some days the patient forgets to log
            save_checkin(user["id"], day, round(min(10, max(0, true_score))))

    click.echo(f"Made-up history added for {email}.")
