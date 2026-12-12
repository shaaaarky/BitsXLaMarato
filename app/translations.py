# All the text shown in the app, in Catalan, Spanish and English.
# To add a text: add a key here with the three languages, then use {{ t("key") }}
# in a template or t("key") in Python. Texts with {name} take values: t("hello", name="Anna").

from flask import g, has_request_context

LANGUAGES = {"ca": "Català", "es": "Español", "en": "English"}
DEFAULT_LANGUAGE = "ca"

STRINGS = {
    # Banner and footer
    "language": {"ca": "Idioma", "es": "Idioma", "en": "Language"},
    "profile_menu": {"ca": "Perfil", "es": "Perfil", "en": "Profile"},
    "nav_profile": {"ca": "El meu perfil", "es": "Mi perfil", "en": "My profile"},
    "nav_edit_profile": {"ca": "Edita el perfil", "es": "Editar perfil", "en": "Edit profile"},
    "logout": {"ca": "Tanca la sessió", "es": "Cerrar sesión", "en": "Log out"},
    "footer": {
        "ca": "Demà, millor és un projecte de la hackathon #BitsXLaMarató. Les previsions són orientatives i no substitueixen el consell del teu equip mèdic.",
        "es": "Demà, millor es un proyecto del hackathon #BitsXLaMarató. Las previsiones son orientativas y no sustituyen el consejo de tu equipo médico.",
        "en": "Demà, millor is a #BitsXLaMarató hackathon project. Forecasts are only a guide and don't replace advice from your medical team.",
    },

    # Landing page
    "landing_eyebrow": {
        "ca": "Per a persones amb esclerosi múltiple",
        "es": "Para personas con esclerosis múltiple",
        "en": "For people with multiple sclerosis",
    },
    "landing_title": {
        "ca": "Anticipa't als dies difícils",
        "es": "Anticípate a los días difíciles",
        "en": "Get ahead of the hard days",
    },
    "landing_lead": {
        "ca": "Demà, millor t'ajuda a fer el seguiment dels teus símptomes, t'avisa quan el temps pot fer que demà sigui un dia més complicat i et calcula què et costarà el dia a dia mentre esperes les ajudes públiques.",
        "es": "Demà, millor te ayuda a hacer el seguimiento de tus síntomas, te avisa cuando el tiempo puede hacer que mañana sea un día más complicado y te calcula cuánto te costará el día a día mientras esperas las ayudas públicas.",
        "en": "Demà, millor helps you keep track of your symptoms, warns you when the weather could make tomorrow a harder day, and works out what day-to-day life will cost while you wait for public support.",
    },
    "enter": {"ca": "Entrar", "es": "Entrar", "en": "Log in"},
    "create_account": {"ca": "Crea un compte", "es": "Crear una cuenta", "en": "Create an account"},
    "features_title": {
        "ca": "Què pots fer amb Demà, millor",
        "es": "Qué puedes hacer con Demà, millor",
        "en": "What you can do with Demà, millor",
    },
    "feature1_title": {"ca": "Registre diari", "es": "Registro diario", "en": "Daily log"},
    "feature1_text": {
        "ca": "Apunta com et trobes cada dia (fatiga, dolor, son…) en menys d'un minut.",
        "es": "Apunta cómo te encuentras cada día (fatiga, dolor, sueño…) en menos de un minuto.",
        "en": "Note how you feel each day (fatigue, pain, sleep…) in under a minute.",
    },
    "feature2_title": {"ca": "Previsió per a demà", "es": "Previsión para mañana", "en": "Tomorrow's forecast"},
    "feature2_text": {
        "ca": "Creuem els teus registres amb la temperatura, la humitat, la pressió i les hores de llum per estimar el risc de brot.",
        "es": "Cruzamos tus registros con la temperatura, la humedad, la presión y las horas de luz para estimar el riesgo de brote.",
        "en": "We combine your logs with temperature, humidity, air pressure and daylight hours to estimate your risk of a relapse.",
    },
    "feature3_title": {"ca": "Calculadora de costos", "es": "Calculadora de costes", "en": "Cost calculator"},
    "feature3_text": {
        "ca": "Descobreix quant et costarà el dia a dia mentre esperes que arribin les ajudes públiques.",
        "es": "Descubre cuánto te costará el día a día mientras esperas a que lleguen las ayudas públicas.",
        "en": "Find out what day-to-day life will cost you while you wait for public support to arrive.",
    },

    # Log in and create account
    "login_title": {"ca": "Inicia sessió", "es": "Inicia sesión", "en": "Log in"},
    "step": {"ca": "Pas {n} de 2", "es": "Paso {n} de 2", "en": "Step {n} of 2"},
    "email": {"ca": "Correu electrònic", "es": "Correo electrónico", "en": "Email"},
    "password": {"ca": "Contrasenya", "es": "Contraseña", "en": "Password"},
    "password_hint": {"ca": "Almenys 8 caràcters.", "es": "Al menos 8 caracteres.", "en": "At least 8 characters."},
    "have_account": {"ca": "Ja tens compte?", "es": "¿Ya tienes cuenta?", "en": "Already have an account?"},
    "no_account": {"ca": "No tens compte?", "es": "¿No tienes cuenta?", "en": "Don't have an account?"},
    "create_one": {"ca": "Crea'n un", "es": "Crea una", "en": "Create one"},
    "flash_bad_login": {
        "ca": "Correu o contrasenya incorrectes.",
        "es": "Correo o contraseña incorrectos.",
        "en": "Wrong email or password.",
    },
    "flash_bad_email": {
        "ca": "Escriu un correu electrònic vàlid.",
        "es": "Escribe un correo electrónico válido.",
        "en": "Enter a valid email address.",
    },
    "flash_short_password": {
        "ca": "La contrasenya ha de tenir almenys 8 caràcters.",
        "es": "La contraseña debe tener al menos 8 caracteres.",
        "en": "Your password must be at least 8 characters long.",
    },
    "flash_email_taken": {
        "ca": "Aquest correu ja està registrat.",
        "es": "Este correo ya está registrado.",
        "en": "This email is already registered.",
    },
    "flash_account_created": {
        "ca": "Compte creat. Ara completa les teves dades.",
        "es": "Cuenta creada. Ahora completa tus datos.",
        "en": "Account created. Now fill in your details.",
    },

    # Home (logged in)
    "hello": {"ca": "Hola, {name}!", "es": "¡Hola, {name}!", "en": "Hi, {name}!"},
    "scale_hint": {
        "ca": "Escala de 0 (molt malament) a 10 (molt bé).",
        "es": "Escala de 0 (muy mal) a 10 (muy bien).",
        "en": "Scale from 0 (very bad) to 10 (very good).",
    },
    "out_of_10": {"ca": "de 10", "es": "de 10", "en": "out of 10"},
    "points_unit": {"ca": "punts", "es": "puntos", "en": "points"},

    # Home: how do you feel today
    "today_title": {"ca": "Com et trobes avui?", "es": "¿Cómo te encuentras hoy?", "en": "How are you feeling today?"},
    "today_intro": {
        "ca": "Tria un número del 0 (molt malament) al 10 (molt bé).",
        "es": "Elige un número del 0 (muy mal) al 10 (muy bien).",
        "en": "Pick a number from 0 (very bad) to 10 (very good).",
    },
    "today_low": {"ca": "Molt malament", "es": "Muy mal", "en": "Very bad"},
    "today_high": {"ca": "Molt bé", "es": "Muy bien", "en": "Very good"},
    "today_save": {"ca": "Desa", "es": "Guardar", "en": "Save"},
    "today_update": {"ca": "Actualitza", "es": "Actualizar", "en": "Update"},
    "today_saved_value": {
        "ca": "Avui has dit que et trobes un {score} de 10. Ho pots canviar si cal.",
        "es": "Hoy has dicho que te encuentras un {score} de 10. Puedes cambiarlo si hace falta.",
        "en": "Today you said you feel {score} out of 10. You can change it if you need to.",
    },
    "flash_checkin_saved": {
        "ca": "Gràcies! Hem desat com et trobes avui.",
        "es": "¡Gracias! Hemos guardado cómo te encuentras hoy.",
        "en": "Thanks! We've saved how you feel today.",
    },
    "flash_checkin_invalid": {
        "ca": "Tria un número del 0 al 10.",
        "es": "Elige un número del 0 al 10.",
        "en": "Choose a number from 0 to 10.",
    },

    # Home: tomorrow
    "tomorrow_title": {"ca": "Estat de demà", "es": "Estado de mañana", "en": "Tomorrow's outlook"},
    "tomorrow_date": {"ca": "Demà, {date}", "es": "Mañana, {date}", "en": "Tomorrow, {date}"},
    "tomorrow_label": {
        "ca": "Com creiem que et trobaràs",
        "es": "Cómo creemos que te encontrarás",
        "en": "How we think you'll feel",
    },
    "status_good": {"ca": "Bon dia", "es": "Buen día", "en": "Good day"},
    "status_good_text": {
        "ca": "Demà hauria de ser un bon dia.",
        "es": "Mañana debería ser un buen día.",
        "en": "Tomorrow should be a good day.",
    },
    "status_fair": {"ca": "Dia regular", "es": "Día regular", "en": "Fair day"},
    "status_fair_text": {
        "ca": "Demà podria ser un dia una mica més complicat. Intenta no carregar-te gaire.",
        "es": "Mañana podría ser un día algo más complicado. Intenta no cargarte demasiado.",
        "en": "Tomorrow could be a slightly harder day. Try not to take on too much.",
    },
    "status_hard": {"ca": "Dia difícil", "es": "Día difícil", "en": "Hard day"},
    "status_hard_text": {
        "ca": "Demà podria ser un dia difícil. Reserva temps per descansar i, si notes símptomes nous, consulta el teu equip mèdic.",
        "es": "Mañana podría ser un día difícil. Reserva tiempo para descansar y, si notas síntomas nuevos, consulta a tu equipo médico.",
        "en": "Tomorrow could be a hard day. Set aside time to rest and, if you notice new symptoms, talk to your medical team.",
    },
    "tomorrow_empty": {
        "ca": "Encara no tenim la previsió de demà. Apareixerà aquí quan estigui llesta.",
        "es": "Todavía no tenemos la previsión de mañana. Aparecerá aquí cuando esté lista.",
        "en": "Tomorrow's forecast isn't ready yet. It will show up here when it is.",
    },

    # Home: history
    "history_title": {"ca": "El teu històric", "es": "Tu historial", "en": "Your history"},
    "history_intro": {
        "ca": "Com t'has trobat els últims {days} dies, comparat amb com crèiem que et trobaries.",
        "es": "Cómo te has encontrado los últimos {days} días, comparado con cómo creíamos que te encontrarías.",
        "en": "How you've felt over the last {days} days, compared with how we thought you'd feel.",
    },
    "series_felt": {"ca": "Com et vas trobar", "es": "Cómo te encontraste", "en": "How you felt"},
    "series_predicted": {"ca": "Previsió", "es": "Previsión", "en": "Forecast"},
    "stat_average": {"ca": "Com t'has trobat de mitjana", "es": "Cómo te has encontrado de media", "en": "Your average"},
    "stat_gap": {
        "ca": "Diferència mitjana amb la previsió",
        "es": "Diferencia media con la previsión",
        "en": "Average gap with the forecast",
    },
    "chart_label": {
        "ca": "Gràfic de com t'has trobat cada dia comparat amb la previsió. Fes servir les fletxes per anar dia a dia.",
        "es": "Gráfico de cómo te has encontrado cada día comparado con la previsión. Usa las flechas para ir día a día.",
        "en": "Chart of how you felt each day compared with the forecast. Use the arrow keys to move day by day.",
    },
    "chart_table": {"ca": "Mostra les dades en una taula", "es": "Mostrar los datos en una tabla", "en": "Show the data as a table"},
    "col_date": {"ca": "Data", "es": "Fecha", "en": "Date"},
    "history_empty": {
        "ca": "Encara no hi ha dades. Quan registris com et trobes cada dia, aquí veuràs com evoluciones.",
        "es": "Todavía no hay datos. Cuando registres cómo te encuentras cada día, aquí verás cómo evolucionas.",
        "en": "No data yet. Once you log how you feel each day, you'll see how you're doing here.",
    },

    # Profile: view and edit
    "profile_complete_title": {"ca": "Completa les teves dades", "es": "Completa tus datos", "en": "Fill in your details"},
    "profile_edit_title": {"ca": "Edita les teves dades", "es": "Edita tus datos", "en": "Edit your details"},
    "edit_details": {"ca": "Edita les dades", "es": "Editar datos", "en": "Edit details"},
    "check_fields": {
        "ca": "Revisa els camps marcats en vermell.",
        "es": "Revisa los campos marcados en rojo.",
        "en": "Please check the fields marked in red.",
    },
    "field_nom": {"ca": "Nom", "es": "Nombre", "en": "First name"},
    "field_cognoms": {"ca": "Cognoms", "es": "Apellidos", "en": "Last name(s)"},
    "field_dni": {"ca": "DNI o NIE", "es": "DNI o NIE", "en": "DNI or NIE"},
    "hint_dni": {"ca": "Exemple: 12345678Z", "es": "Ejemplo: 12345678Z", "en": "Example: 12345678Z"},
    "field_telefon": {"ca": "Telèfon", "es": "Teléfono", "en": "Phone"},
    "hint_telefon": {"ca": "Exemple: 612 345 678", "es": "Ejemplo: 612 345 678", "en": "Example: 612 345 678"},
    "field_data_naixement": {"ca": "Data de naixement", "es": "Fecha de nacimiento", "en": "Date of birth"},
    "field_sexe": {"ca": "Sexe", "es": "Sexo", "en": "Sex"},
    "sex_dona": {"ca": "Dona", "es": "Mujer", "en": "Female"},
    "sex_home": {"ca": "Home", "es": "Hombre", "en": "Male"},
    "sex_altre": {"ca": "Altre", "es": "Otro", "en": "Other"},
    "sex_no_ho_dic": {"ca": "Prefereixo no dir-ho", "es": "Prefiero no decirlo", "en": "Prefer not to say"},
    "save_continue": {"ca": "Desa i continua", "es": "Guardar y continuar", "en": "Save and continue"},
    "save_changes": {"ca": "Desa els canvis", "es": "Guardar cambios", "en": "Save changes"},
    "cancel": {"ca": "Cancel·la", "es": "Cancelar", "en": "Cancel"},
    "flash_profile_saved": {"ca": "Dades desades.", "es": "Datos guardados.", "en": "Details saved."},

    # Profile: format errors
    "err_nom_required": {"ca": "Escriu el nom.", "es": "Escribe el nombre.", "en": "Enter your first name."},
    "err_cognoms_required": {"ca": "Escriu els cognoms.", "es": "Escribe los apellidos.", "en": "Enter your last name."},
    "err_too_long": {
        "ca": "Massa llarg: màxim {max} caràcters.",
        "es": "Demasiado largo: máximo {max} caracteres.",
        "en": "Too long: {max} characters maximum.",
    },
    "err_name_chars": {
        "ca": "Només pot tenir lletres, espais, guions i apòstrofs.",
        "es": "Solo puede tener letras, espacios, guiones y apóstrofos.",
        "en": "Only letters, spaces, hyphens and apostrophes are allowed.",
    },
    "err_dni_required": {"ca": "Escriu el DNI o NIE.", "es": "Escribe el DNI o NIE.", "en": "Enter your DNI or NIE."},
    "err_dni_invalid": {
        "ca": "DNI o NIE no vàlid. Revisa els números i la lletra.",
        "es": "DNI o NIE no válido. Revisa los números y la letra.",
        "en": "Invalid DNI or NIE. Check the numbers and the letter.",
    },
    "err_dni_taken": {
        "ca": "Aquest DNI ja està registrat en un altre compte.",
        "es": "Este DNI ya está registrado en otra cuenta.",
        "en": "This DNI is already registered to another account.",
    },
    "err_phone_required": {"ca": "Escriu el telèfon.", "es": "Escribe el teléfono.", "en": "Enter your phone number."},
    "err_phone_invalid": {
        "ca": "Ha de ser un telèfon de 9 xifres que comenci per 6, 7, 8 o 9.",
        "es": "Debe ser un teléfono de 9 cifras que empiece por 6, 7, 8 o 9.",
        "en": "It must be a 9-digit number starting with 6, 7, 8 or 9.",
    },
    "err_date_invalid": {"ca": "Escriu una data vàlida.", "es": "Escribe una fecha válida.", "en": "Enter a valid date."},
    "err_date_future": {
        "ca": "La data de naixement no pot ser futura.",
        "es": "La fecha de nacimiento no puede ser futura.",
        "en": "Your date of birth can't be in the future.",
    },
    "err_date_old": {"ca": "Revisa l'any de naixement.", "es": "Revisa el año de nacimiento.", "en": "Check the year of birth."},
    "err_sex_required": {"ca": "Tria una opció.", "es": "Elige una opción.", "en": "Choose an option."},
}


def current_language():
    if has_request_context() and getattr(g, "lang", None) in LANGUAGES:
        return g.lang
    return DEFAULT_LANGUAGE


def format_number(value):
    """6.5 -> "6,5" in Catalan and Spanish, "6.5" in English. Whole numbers have no decimals."""
    text = f"{value:.1f}".removesuffix(".0")
    return text if current_language() == "en" else text.replace(".", ",")


def t(key, **values):
    """Returns the text for `key` in the current language (the key itself if it's missing)."""
    texts = STRINGS.get(key)
    if texts is None:
        return key
    text = texts.get(current_language()) or texts[DEFAULT_LANGUAGE]
    return text.format(**values) if values else text
