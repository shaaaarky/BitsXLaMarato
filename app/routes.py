from datetime import date, timedelta
from functools import wraps

from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for

from .charts import history_chart
from .forecast import STATUS, checkins_count, explain, update_tomorrow
from .handle_costs import (
    CATEGORIES, add_expense, delete_expense, get_aid, get_expenses, hidden_cost, save_aid,
    validate_aid, validate_expense,
)
from .handle_login import (
    check_login, check_password, create_account, delete_user, get_user, set_deactivated,
    set_email_notifications, validate_login_details,
)
from .handle_profile import SEXES, get_profile, save_profile, validate_profile
from .handle_status import (
    QUESTIONS, get_checkin, get_history, get_prediction, get_streak, save_checkin, summarize,
    validate_checkin,
)
from .handle_visits import KINDS, add_visit, delete_visit, get_visits, validate_visit, visit_calendar
from .risk import nivell_de_risc
from .translations import DEFAULT_LANGUAGE, LANGUAGES, format_money, format_number, t

bp = Blueprint("main", __name__)


# ---- Things every page needs ----

@bp.before_app_request
def load_request_state():
    # Language, accessibility mode and dark mode chosen in Settings (cookies, so they work
    # before logging in and survive logging out)
    lang = request.cookies.get("lang")
    g.lang = lang if lang in LANGUAGES else DEFAULT_LANGUAGE
    g.large_text = request.cookies.get("large_text") == "1"
    g.dark = request.cookies.get("dark") == "1"

    # The logged-in user, if any. If their account no longer exists (e.g. someone reset
    # the database) or they deactivated it from another device, log them out.
    g.user = get_user(session["user_id"]) if "user_id" in session else None
    if "user_id" in session and (g.user is None or g.user["deactivated_on"]):
        session.clear()
        g.user = None
    g.profile = get_profile(g.user["id"]) if g.user else None  # their name, for the menu


@bp.app_context_processor
def template_helpers():
    return {"t": t, "languages": LANGUAGES}


@bp.app_template_filter("num")
def number_filter(value):
    """6.5 -> 6,5 (or 6.5 in English)"""
    return format_number(value)


@bp.app_template_filter("money")
def money_filter(amount):
    """1234.5 -> 1.234,50 € (or €1,234.50 in English)"""
    return format_money(amount)


@bp.app_template_filter("phone")
def format_phone(number):
    """612345678 -> 612 345 678"""
    return f"{number[:3]} {number[3:6]} {number[6:]}"


@bp.app_template_filter("date_dmy")
def format_date(value):
    """1990-05-17 (text or date) -> 17/05/1990"""
    if isinstance(value, str):
        value = date.fromisoformat(value)
    return value.strftime("%d/%m/%Y")


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("main.login"))
        return view(*args, **kwargs)
    return wrapped


ONE_YEAR = 60 * 60 * 24 * 365


def remember(response, name, value):
    """Saves a display preference in a cookie for a year (or forgets it when value is None)."""
    if value is None:
        response.delete_cookie(name)
    else:
        response.set_cookie(name, value, max_age=ONE_YEAR, samesite="Lax")


# ---- Home: landing page, or the check-in button, tomorrow's forecast and the history ----

@bp.route("/")
def index():
    if "user_id" not in session:
        return render_template("landing.html")
    user_id = session["user_id"]
    profile = get_profile(user_id)
    if profile is None:  # created the account but never filled in their details
        return redirect(url_for("main.edit_profile"))

    tomorrow = date.today() + timedelta(days=1)
    prediction = get_prediction(user_id, tomorrow)
    forecast_status = "ok"
    if prediction is None:  # first visit today, or not enough data yet
        forecast_status = update_tomorrow(user_id)
        prediction = get_prediction(user_id, tomorrow)
    status = STATUS[nivell_de_risc(prediction["risk"])] if prediction else None

    # The history starts the day the profile was made
    history_start = date.fromisoformat(profile["created_on"]) if profile["created_on"] else date.today()
    history = get_history(user_id, history_start)
    return render_template(
        "index.html",
        profile=profile,
        checkin=get_checkin(user_id, date.today()),
        tomorrow=tomorrow,
        prediction=prediction,
        status=status,
        streak=get_streak(user_id),
        outlook=explain(prediction["details"], status) if prediction else None,
        forecast_status=forecast_status,
        checkins_count=checkins_count(user_id),
        history_start=history_start,
        summary=summarize(history),
        chart=history_chart(history),
        cost=hidden_cost(get_expenses(user_id), get_aid(user_id)),
    )


# ---- Daily check-in: one question at a time, with a slider from 1 to 100 ----

@bp.route("/registre", methods=["GET", "POST"])
@login_required
def checkin():
    user_id = session["user_id"]
    errors = {}
    if request.method == "POST":
        data, errors = validate_checkin(request.form)
        if not errors:
            save_checkin(user_id, date.today(), data)
            update_tomorrow(user_id)  # new answers, new forecast
            streak = get_streak(user_id)
            if streak["days"] >= 2:  # a day in a row: congratulate them, with the flame
                flash(t("flash_checkin_streak", n=streak["days"]), "streak")
            else:
                flash(t("flash_checkin_saved"), "success")
            return redirect(url_for("main.index"))
        flash(t("flash_checkin_invalid"))
        values = request.form
    else:
        values = get_checkin(user_id, date.today()) or {}  # changing today's answers

    # Each slider starts on today's answer, or in the middle
    questions = []
    for name in QUESTIONS:
        value = values.get(name)
        value = int(value) if str(value).isdigit() and 1 <= int(value) <= 100 else 50
        questions.append({"name": name, "value": value, "kind": "quality" if name in ("score", "sleep") else "amount"})
    return render_template("checkin.html", questions=questions, errors=errors)


# ---- Hidden cost calculator ----

@bp.route("/costos", methods=["GET", "POST"])
@login_required
def costs():
    user_id = session["user_id"]
    expense_errors, aid_errors = {}, {}
    if request.method == "POST":
        if request.form.get("form") == "aid":
            data, aid_errors = validate_aid(request.form)
            if not aid_errors:
                save_aid(user_id, data)
                flash(t("flash_aid_saved"), "success")
                return redirect(url_for("main.costs"))
        else:
            data, expense_errors = validate_expense(request.form)
            if not expense_errors:
                add_expense(user_id, data)
                flash(t("flash_expense_added"), "success")
                return redirect(url_for("main.costs"))

    expenses = get_expenses(user_id)
    aid = get_aid(user_id)
    today = date.today().isoformat()
    return render_template(
        "costs.html",
        expenses=expenses,
        aid=aid,
        cost=hidden_cost(expenses, aid),
        categories=CATEGORIES,
        expense_errors=expense_errors,
        expense_values=request.form if expense_errors else {"date": today},
        aid_errors=aid_errors,
        aid_values=request.form if aid_errors else (aid or {}),
        today=today,
    )


@bp.route("/costos/<int:expense_id>/esborra", methods=["POST"])
@login_required
def remove_expense(expense_id):
    delete_expense(session["user_id"], expense_id)
    flash(t("flash_expense_deleted"), "success")
    return redirect(url_for("main.costs"))


# ---- Visits to the doctor: note down past consultations ----

@bp.route("/visites", methods=["GET", "POST"])
@login_required
def visits():
    user_id = session["user_id"]
    errors = {}
    if request.method == "POST":
        data, errors = validate_visit(request.form)
        if not errors:
            add_visit(user_id, data)
            flash(t("flash_visit_added"), "success")
            return redirect(url_for("main.visits", mes=data["date"][:7]))  # the calendar on its month
    today = date.today().isoformat()
    visits = get_visits(user_id)
    return render_template(
        "visits.html",
        visits=visits,
        calendar=visit_calendar(visits, request.args.get("mes")),
        kinds=KINDS,
        errors=errors,
        values=request.form if errors else {"date": today},
        today=today,
    )


@bp.route("/visites/<int:visit_id>/esborra", methods=["POST"])
@login_required
def remove_visit(visit_id):
    delete_visit(session["user_id"], visit_id)
    flash(t("flash_visit_deleted"), "success")
    return redirect(url_for("main.visits"))


# ---- Log in and create an account ----

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = check_login(request.form["email"].strip().lower(), request.form["password"])
        if user is None:
            flash(t("flash_bad_login"))
        else:
            if user["deactivated_on"]:  # logging in turns a deactivated account back on
                set_deactivated(user["id"], False)
                flash(t("flash_reactivated"), "success")
            session.clear()
            session["user_id"] = user["id"]
            session["email"] = user["email"]
            streak = get_streak(user["id"])
            if streak["days"] >= 2:  # welcome back with the streak, and a nudge if today's is missing
                key = "streak_welcome_done" if streak["today"] else "streak_welcome_keep"
                flash(t(key, n=streak["days"]), "streak")
            return redirect(url_for("main.index"))
    return render_template("login.html")


@bp.route("/register", methods=["GET", "POST"])
def register():
    """Name, then the other details, then email and password. The account is only made
    once all of it is right, so there's never an account without its details."""
    errors = {}
    values = {}
    if request.method == "POST":
        profile, errors = validate_profile(request.form)
        email, password, login_errors = validate_login_details(request.form)
        errors.update(login_errors)
        if not errors:
            user_id = create_account(email, password, profile)
            if user_id is None:  # someone took the email a moment ago
                errors["email"] = t("flash_email_taken")
            else:
                session.clear()
                session["user_id"] = user_id
                session["email"] = email
                flash(t("flash_account_created"), "success")
                return redirect(url_for("main.index"))
        # Show back what they typed, except the password
        values = {key: value for key, value in request.form.items() if key != "password"}
    return render_template("signup.html", values=values, errors=errors, sexes=SEXES, **birth_date_limits())


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("main.index"))


# ---- Profile ----

@bp.route("/perfil")
@login_required
def profile():
    profile = get_profile(session["user_id"])
    if profile is None:
        return redirect(url_for("main.edit_profile"))
    return render_template("profile.html", profile=profile)


@bp.route("/perfil/editar", methods=["GET", "POST"])
@login_required
def edit_profile():
    user_id = session["user_id"]
    first_time = get_profile(user_id) is None
    errors = {}
    if request.method == "POST":
        data, errors = validate_profile(request.form)
        if not errors:
            save_profile(user_id, data)
            flash(t("flash_profile_saved"), "success")
            # First time: on to the app. Editing later: back to the profile.
            return redirect(url_for("main.index" if first_time else "main.profile"))
        values = request.form  # show back what they typed
    else:
        values = dict(get_profile(user_id) or {})

    return render_template(
        "profile_edit.html", values=values, errors=errors, sexes=SEXES, first_time=first_time,
        **birth_date_limits(),
    )


def birth_date_limits():
    today = date.today()
    return {"min_date": today.replace(year=today.year - 120).isoformat(), "max_date": today.isoformat()}


# ---- Settings: display (for everyone); notifications and, folded away, deactivate or
#      delete the account (when logged in) ----

@bp.route("/configuracio", methods=["GET", "POST"])
def settings():
    if request.method == "POST":
        response = redirect(url_for("main.settings"))
        if request.form.get("form") == "display":
            lang = request.form.get("lang")
            if lang in LANGUAGES:
                remember(response, "lang", lang)
                g.lang = lang  # so the "saved" message is already in the new language
            # Accessibility mode: very big text, stronger contrast and everything in one column
            remember(response, "large_text", "1" if request.form.get("large_text") == "1" else None)
            remember(response, "dark", "1" if request.form.get("dark") == "1" else None)
        elif g.user:
            set_email_notifications(g.user["id"], request.form.get("email_notifications") == "1")
        else:
            return redirect(url_for("main.login"))
        flash(t("flash_settings_saved"), "success")
        return response
    return render_template("settings.html")


@bp.route("/configuracio/desactiva", methods=["POST"])
@login_required
def deactivate_account():
    set_deactivated(g.user["id"], True)
    session.clear()
    flash(t("flash_deactivated"), "success")
    return redirect(url_for("main.index"))


@bp.route("/configuracio/esborra", methods=["GET", "POST"])
@login_required
def delete_account():
    """Asks for the password and a tick before deleting anything."""
    errors = {}
    if request.method == "POST":
        if not check_password(g.user, request.form.get("password", "")):
            errors["password"] = t("err_wrong_password")
        if request.form.get("confirm") != "1":
            errors["confirm"] = t("err_confirm_delete")
        if not errors:
            delete_user(g.user["id"])
            session.clear()
            flash(t("flash_deleted"), "success")
            return redirect(url_for("main.index"))
    return render_template("delete_account.html", errors=errors)
