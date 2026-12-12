from datetime import date, timedelta
from functools import wraps

from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for

from .charts import history_chart
from .forecast import STATUS, checkins_count, update_tomorrow
from .handle_costs import (
    CATEGORIES, add_expense, delete_expense, get_aid, get_expenses, hidden_cost, save_aid,
    validate_aid, validate_expense,
)
from .handle_login import check_login, create_user, get_user
from .handle_profile import SEXES, get_profile, save_profile, validate_profile
from .handle_status import (
    QUESTIONS, get_checkin, get_history, get_prediction, save_checkin, summarize,
    validate_checkin,
)
from .risk import nivell_de_risc
from .translations import DEFAULT_LANGUAGE, LANGUAGES, format_money, format_number, t

bp = Blueprint("main", __name__)


# ---- Things every page needs ----

@bp.before_app_request
def load_request_state():
    # Language and accessibility mode chosen in the banner (cookies, so they survive logging out)
    lang = request.cookies.get("lang")
    g.lang = lang if lang in LANGUAGES else DEFAULT_LANGUAGE
    g.large_text = request.cookies.get("large_text") == "1"

    # The logged-in user, if any. If their account no longer exists
    # (e.g. someone reset the database), log them out.
    g.user = get_user(session["user_id"]) if "user_id" in session else None
    if "user_id" in session and g.user is None:
        session.clear()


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


def back_to_page():
    """Redirect to ?next= (the page the user was on), but only to paths inside this site."""
    next_page = request.args.get("next", "/")
    if not next_page.startswith("/") or next_page.startswith(("//", "/\\")):
        next_page = "/"
    return redirect(next_page)


@bp.route("/idioma/<lang>")
def set_language(lang):
    response = back_to_page()
    if lang in LANGUAGES:
        response.set_cookie("lang", lang, max_age=ONE_YEAR, samesite="Lax")
    return response


@bp.route("/text-gran/<state>")
def set_large_text(state):
    # Accessibility mode: very big text, stronger contrast and everything in one column
    response = back_to_page()
    if state == "on":
        response.set_cookie("large_text", "1", max_age=ONE_YEAR, samesite="Lax")
    else:
        response.delete_cookie("large_text")
    return response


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

    # The history starts the day the profile was made
    history_start = date.fromisoformat(profile["created_on"]) if profile["created_on"] else date.today()
    history = get_history(user_id, history_start)
    return render_template(
        "index.html",
        profile=profile,
        checkin=get_checkin(user_id, date.today()),
        tomorrow=tomorrow,
        prediction=prediction,
        status=STATUS[nivell_de_risc(prediction["risk"])] if prediction else None,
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


# ---- Log in and create an account ----

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = check_login(request.form["email"].strip().lower(), request.form["password"])
        if user is None:
            flash(t("flash_bad_login"))
        else:
            session.clear()
            session["user_id"] = user["id"]
            session["email"] = user["email"]
            return redirect(url_for("main.index"))
    return render_template("login.html", register=False)


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        password = request.form["password"]
        if "@" not in email:
            flash(t("flash_bad_email"))
        elif len(password) < 8:
            flash(t("flash_short_password"))
        else:
            user_id = create_user(email, password)
            if user_id is None:
                flash(t("flash_email_taken"))
            else:
                # Log in straight away and ask for their personal details
                session.clear()
                session["user_id"] = user_id
                session["email"] = email
                flash(t("flash_account_created"), "success")
                return redirect(url_for("main.edit_profile"))
    return render_template("login.html", register=True)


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
        data, errors = validate_profile(request.form, user_id)
        if not errors:
            save_profile(user_id, data)
            flash(t("flash_profile_saved"), "success")
            # First time: on to the app. Editing later: back to the profile.
            return redirect(url_for("main.index" if first_time else "main.profile"))
        values = request.form  # show back what they typed
    else:
        values = dict(get_profile(user_id) or {})

    today = date.today()
    return render_template(
        "profile_edit.html",
        values=values,
        errors=errors,
        sexes=SEXES,
        first_time=first_time,
        min_date=today.replace(year=today.year - 120).isoformat(),
        max_date=today.isoformat(),
    )
