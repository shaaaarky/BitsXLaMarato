# This program handles the personal details asked right after creating an account:
# it checks that every field has the right format and saves them in the profiles table.

import re
from datetime import date

from .db import get_db
from .translations import t

SEXES = ("dona", "home", "altre", "no_ho_dic")  # labels: "sex_<value>" in translations.py

DNI_LETTERS = "TRWAGMYFPDXBNJZSQVHLCKE"
NAME_SYMBOLS = " -'’·"  # spaces, hyphens, apostrophes and the Catalan middle dot (Gal·la)


def valid_dni(dni):
    """Spanish DNI (12345678Z) or NIE (X1234567L), including the check letter."""
    match = re.fullmatch(r"(\d{8}|[XYZ]\d{7})([A-Z])", dni)
    if not match:
        return False
    number, letter = match.groups()
    if number[0] in "XYZ":  # NIE: X=0, Y=1, Z=2
        number = str("XYZ".index(number[0])) + number[1:]
    return DNI_LETTERS[int(number) % 23] == letter


def dni_taken(dni, user_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT 1 FROM profiles WHERE dni = ? AND user_id != ?", (dni, user_id)
        ).fetchone()
    return row is not None


def validate_profile(form, user_id):
    """Returns (data, errors). data has the cleaned values; errors maps field -> message."""
    data, errors = {}, {}

    for field, max_length in (("nom", 50), ("cognoms", 100)):
        value = " ".join(form.get(field, "").split())  # trims and collapses spaces
        data[field] = value
        if not value:
            errors[field] = t(f"err_{field}_required")
        elif len(value) > max_length:
            errors[field] = t("err_too_long", max=max_length)
        elif not all(c.isalpha() or c in NAME_SYMBOLS for c in value):
            errors[field] = t("err_name_chars")

    dni = re.sub(r"[\s.-]", "", form.get("dni", "")).upper()
    data["dni"] = dni
    if not dni:
        errors["dni"] = t("err_dni_required")
    elif not valid_dni(dni):
        errors["dni"] = t("err_dni_invalid")
    elif dni_taken(dni, user_id):
        errors["dni"] = t("err_dni_taken")

    phone = re.sub(r"[\s().-]", "", form.get("telefon", ""))
    phone = re.sub(r"^(\+34|0034)", "", phone)
    data["telefon"] = phone
    if not phone:
        errors["telefon"] = t("err_phone_required")
    elif not re.fullmatch(r"[6789]\d{8}", phone):
        errors["telefon"] = t("err_phone_invalid")

    try:
        born = date.fromisoformat(form.get("data_naixement", ""))
    except ValueError:
        born = None
    today = date.today()
    if born is None:
        errors["data_naixement"] = t("err_date_invalid")
    elif born > today:
        errors["data_naixement"] = t("err_date_future")
    elif born.year < today.year - 120:
        errors["data_naixement"] = t("err_date_old")
    else:
        data["data_naixement"] = born.isoformat()

    sexe = form.get("sexe", "")
    data["sexe"] = sexe
    if sexe not in SEXES:
        errors["sexe"] = t("err_choose")

    return data, errors


def get_profile(user_id):
    """Returns the profile row, or None if the user hasn't filled it in yet."""
    with get_db() as conn:
        return conn.execute("SELECT * FROM profiles WHERE user_id = ?", (user_id,)).fetchone()


def save_profile(user_id, data):
    """Creates the profile (remembering today as the day it started), or updates it."""
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO profiles (user_id, nom, cognoms, dni, telefon, data_naixement, sexe, created_on)
            VALUES (:user_id, :nom, :cognoms, :dni, :telefon, :data_naixement, :sexe, :created_on)
            ON CONFLICT (user_id) DO UPDATE SET
                nom = excluded.nom,
                cognoms = excluded.cognoms,
                dni = excluded.dni,
                telefon = excluded.telefon,
                data_naixement = excluded.data_naixement,
                sexe = excluded.sexe
            """,
            {"user_id": user_id, **data, "created_on": date.today().isoformat()},
        )
