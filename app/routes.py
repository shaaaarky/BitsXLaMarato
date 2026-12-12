from datetime import date, timedelta
from functools import wraps

from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for

from .charts_graphs import history_chart
from .handle_login import check_login, create_user, get_user
from .handle_profile import SEXES, get_profile, save_profile, validate_profile
from .handle_status import (
    HISTORY_DAYS, get_checkin, get_history, get_prediction, save_checkin, status_level, summarize,
)
from .translations import DEFAULT_LANGUAGE, LANGUAGES, format_number, t

bp = Blueprint("main", __name__)


@bp.before_app_request
def load_request_state():
    # Language chosen in the banner (saved in a cookie so it survives logging out)
    lang = request.cookies.get("lang")
    g.lang = lang if lang in LANGUAGES else DEFAULT_LANGUAGE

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


@bp.route("/idioma/<lang>")
def set_language(lang):
    # Go back to the page the user was on (only paths inside this site)
    next_page = request.args.get("next", "/")
    if not next_page.startswith("/") or next_page.startswith(("//", "/\\")):
        next_page = "/"
    response = redirect(next_page)
    if lang in LANGUAGES:
        response.set_cookie("lang", lang, max_age=60 * 60 * 24 * 365, samesite="Lax")
    return response


@bp.route("/")
def index():
    # Logged out: the landing page explaining the app. Logged in: the user's home.
    if "user_id" not in session:
        return render_template("landing.html")
    user_id = session["user_id"]
    profile = get_profile(user_id)
    if profile is None:  # created the account but never filled in their details
        return redirect(url_for("main.edit_profile"))

    tomorrow = date.today() + timedelta(days=1)
    prediction = get_prediction(user_id, tomorrow)  # None until the algorithm writes one
    history = get_history(user_id)
    return render_template(
        "index.html",
        profile=profile,
        today_score=get_checkin(user_id, date.today()),
        tomorrow=tomorrow,
        prediction=prediction,
        status=None if prediction is None else status_level(prediction),
        history_days=HISTORY_DAYS,
        summary=summarize(history),
        chart=history_chart(history),
    )


@bp.route("/avui", methods=["POST"])
@login_required
def checkin():
    # "How are you feeling today?" form at the top of the home page
    score = request.form.get("score", "")
    if score.isdigit() and 0 <= int(score) <= 10:
        save_checkin(session["user_id"], date.today(), int(score))
        flash(t("flash_checkin_saved"), "success")
    else:
        flash(t("flash_checkin_invalid"))
    return redirect(url_for("main.index"))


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


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("main.index"))
