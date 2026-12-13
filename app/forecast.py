# Connects the forecasting model (risk.py, by Jordi) with the app: it takes the patient's last
# 5 check-ins and the weather (weather.py), runs the model and saves the result as a prediction.

from datetime import date, timedelta

from .handle_status import get_recent_checkins, save_prediction
from .risk import DiaHistoric, PrevisioDema, prediu_dema
from .translations import t
from .weather import get_daily_weather

DAYS_NEEDED = 5     # the model needs the last 5 days
LOOKBACK_DAYS = 14  # ...taken from the check-ins of the last two weeks

STATUS = {"baix": "good", "moderat": "fair", "alt": "hard"}  # model level -> how the page shows it


def wellbeing_from_risk(risk):
    """The model gives a risk from 0 to 100 (higher = harder day). The app compares the forecast
    with how the patient felt (higher = better), so we flip it: risk 0 -> 100, risk 100 -> 0."""
    return round(100 - risk, 1)


def to_model_scale(answer):
    """The check-in sliders go from 1 to 100; the model (risk.py) works on 1 to 5."""
    return 1 + (answer - 1) * 4 / 99


def predict_day(user_id, day, weather):
    """Runs the model for `day` and saves it. Returns "ok", "not_enough_data" or "no_weather"."""
    checkins = get_recent_checkins(user_id, before=day, days=LOOKBACK_DAYS)[-DAYS_NEEDED:]
    if len(checkins) < DAYS_NEEDED:
        return "not_enough_data"
    if weather is None or day not in weather or any(c["date"] not in weather for c in checkins):
        return "no_weather"

    last_days = [
        DiaHistoric(
            fatigue=to_model_scale(c["fatigue"]), sleep=to_model_scale(c["sleep"]),
            stress=to_model_scale(c["stress"]), activity=to_model_scale(c["activity"]),
            impact=to_model_scale(c["impact"]),
            tmax=weather[c["date"]]["tmax"],
            pressure=weather[c["date"]]["pressure"],
            daylight=weather[c["date"]]["daylight"],
        )
        for c in checkins
    ]
    forecast = weather[day]
    result = prediu_dema(last_days, PrevisioDema(
        tmax=forecast["tmax"], humidity=forecast["humidity"],
        pressure=forecast["pressure"], daylight=forecast["daylight"],
    ))
    save_prediction(
        user_id, day,
        score=wellbeing_from_risk(result.score),
        risk=result.score,
        details={
            "level": result.nivell,
            "factors": [{"key": key, "value": value} for key, _points, value in result.factors],
            "weather": forecast,
        },
    )
    return "ok"


def update_tomorrow(user_id):
    """Recalculates tomorrow's forecast. Returns "ok", "not_enough_data" or "no_weather"."""
    tomorrow = date.today() + timedelta(days=1)
    if len(get_recent_checkins(user_id, before=tomorrow, days=LOOKBACK_DAYS)) < DAYS_NEEDED:
        return "not_enough_data"  # don't call the weather API if we can't use it anyway
    return predict_day(user_id, tomorrow, get_daily_weather())


def explain(details, status):
    """Tomorrow's forecast in one plain sentence: the weather, the one thing that weighs most
    (only on fair or hard days) and how we think they'll feel. For example:
    "Demà farà sol i, pel que has registrat aquests últims dies, creiem que et trobaràs bé."
    Texts: "sky_*", "why_*", "outcome_*" and "outlook_*" in translations.py."""
    details = details or {}
    sky = (details.get("weather") or {}).get("sky")  # forecasts made before we had it: no sky
    weather = t("sky_" + sky) if sky else None
    outcome = t("outcome_" + status)
    factors = details.get("factors") or []
    if status != "good" and factors:
        top = factors[0]  # the model lists them from most to least important
        value = round(top["value"]) if top.get("value") is not None else ""
        reason = t("why_" + top["key"], value=value)
        if weather:
            sentence = t("outlook_reason", weather=weather, reason=reason, outcome=outcome)
        else:
            sentence = t("outlook_reason_noweather", reason=reason, outcome=outcome)
    elif weather:
        sentence = t("outlook_plain", weather=weather, outcome=outcome)
    else:
        sentence = t("outlook_plain_noweather", outcome=outcome)
    return sentence[0].upper() + sentence[1:]


def checkins_count(user_id):
    """How many complete check-ins the model can use right now (for "you have 3 of 5")."""
    tomorrow = date.today() + timedelta(days=1)
    return len(get_recent_checkins(user_id, before=tomorrow, days=LOOKBACK_DAYS))
