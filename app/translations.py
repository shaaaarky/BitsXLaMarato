# All the text shown in the app, in Catalan, Spanish and English.
# To add a text: add a key here with the three languages, then use {{ t("key") }}
# in a template or t("key") in Python. Texts with {name} take values: t("hello", name="Anna").

from flask import g, has_request_context

LANGUAGES = {"ca": "Català", "es": "Español", "en": "English"}
DEFAULT_LANGUAGE = "ca"

STRINGS = {
    # Banner
    "menu": {"ca": "Menú", "es": "Menú", "en": "Menu"},
    "language": {"ca": "Idioma", "es": "Idioma", "en": "Language"},
    "nav_profile": {"ca": "El meu perfil", "es": "Mi perfil", "en": "My profile"},
    "logout": {"ca": "Tanca la sessió", "es": "Cerrar sesión", "en": "Log out"},
    "nav_settings": {"ca": "Configuració", "es": "Configuración", "en": "Settings"},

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
        "ca": "Segueix els teus símptomes, mira com et pots trobar demà i calcula què et costa el dia a dia.",
        "es": "Sigue tus síntomas, mira cómo te puedes encontrar mañana y calcula cuánto te cuesta el día a día.",
        "en": "Track your symptoms, see how tomorrow might go and work out what day-to-day life costs you.",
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
        "ca": "Com et trobes, en menys d'un minut.",
        "es": "Cómo te encuentras, en menos de un minuto.",
        "en": "How you feel, in under a minute.",
    },
    "feature2_title": {"ca": "Previsió per a demà", "es": "Previsión para mañana", "en": "Tomorrow's forecast"},
    "feature2_text": {
        "ca": "A partir dels teus registres i del temps.",
        "es": "A partir de tus registros y del tiempo.",
        "en": "From your logs and the weather.",
    },
    "feature3_title": {"ca": "Calculadora de costos", "es": "Calculadora de costes", "en": "Cost calculator"},
    "feature3_text": {
        "ca": "El que pagues mentre esperes les ajudes.",
        "es": "Lo que pagas mientras esperas las ayudas.",
        "en": "What you pay while you wait for support.",
    },

    # Log in and create account
    "login_title": {"ca": "Inicia sessió", "es": "Inicia sesión", "en": "Log in"},
    "step": {"ca": "Pas {n} de {total}", "es": "Paso {n} de {total}", "en": "Step {n} of {total}"},
    "signup_name_title": {"ca": "Com et dius?", "es": "¿Cómo te llamas?", "en": "What's your name?"},
    "signup_about_title": {"ca": "Una mica més sobre tu", "es": "Un poco más sobre ti", "en": "A bit more about you"},
    "signup_login_title": {"ca": "Amb què entraràs", "es": "Con qué entrarás", "en": "How you'll log in"},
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
        "ca": "S'ha creat el teu compte.",
        "es": "Se ha creado tu cuenta.",
        "en": "Your account has been created.",
    },
    "flash_reactivated": {
        "ca": "Hola de nou! Hem tornat a activar el teu compte.",
        "es": "¡Hola de nuevo! Hemos vuelto a activar tu cuenta.",
        "en": "Welcome back! Your account is active again.",
    },

    # Loading screen (static/js/loading.js)
    "loading_signup": {"ca": "Creant el teu compte…", "es": "Creando tu cuenta…", "en": "Creating your account…"},
    "loading_login": {"ca": "Entrant…", "es": "Entrando…", "en": "Logging in…"},
    "loading_checkin": {
        "ca": "Desant i calculant la previsió de demà…",
        "es": "Guardando y calculando la previsión de mañana…",
        "en": "Saving and working out tomorrow's forecast…",
    },
    "loading_saving": {"ca": "Desant…", "es": "Guardando…", "en": "Saving…"},
    "loading_delete": {"ca": "Esborrant el compte…", "es": "Borrando la cuenta…", "en": "Deleting your account…"},

    # Settings
    "settings_display": {"ca": "Pantalla", "es": "Pantalla", "en": "Display"},
    "large_text": {"ca": "Text gran", "es": "Texto grande", "en": "Large text"},
    "large_text_hint": {
        "ca": "Lletra molt més gran, més contrast i tot en una sola columna.",
        "es": "Letra mucho más grande, más contraste y todo en una sola columna.",
        "en": "Much bigger text, more contrast and everything in one column.",
    },
    "dark_mode": {"ca": "Mode fosc", "es": "Modo oscuro", "en": "Dark mode"},
    "dark_mode_hint": {
        "ca": "Colors foscos, més suaus per a la vista quan hi ha poca llum.",
        "es": "Colores oscuros, más suaves para la vista cuando hay poca luz.",
        "en": "Dark colours, easier on the eyes in low light.",
    },
    "settings_notifications": {"ca": "Avisos", "es": "Avisos", "en": "Notifications"},
    "notify_email": {"ca": "Avisos per correu electrònic", "es": "Avisos por correo electrónico", "en": "Email notifications"},
    "notify_email_hint": {
        "ca": "T'escriurem a {email} quan demà pugui ser un dia difícil.",
        "es": "Te escribiremos a {email} cuando mañana pueda ser un día difícil.",
        "en": "We'll write to {email} when tomorrow could be a hard day.",
    },
    "flash_settings_saved": {"ca": "Preferències desades.", "es": "Preferencias guardadas.", "en": "Preferences saved."},
    "account_zone": {
        "ca": "Desactivar o esborrar el compte",
        "es": "Desactivar o borrar la cuenta",
        "en": "Deactivate or delete your account",
    },
    "deactivate_title": {"ca": "Desactiva el compte", "es": "Desactivar la cuenta", "en": "Deactivate your account"},
    "deactivate_text": {
        "ca": "Tanquem la sessió i el compte queda en pausa, sense avisos. No perds cap dada: quan tornis a entrar, es tornarà a activar.",
        "es": "Cerramos la sesión y la cuenta queda en pausa, sin avisos. No pierdes ningún dato: cuando vuelvas a entrar, se volverá a activar.",
        "en": "We log you out and pause your account, with no notifications. You don't lose any data: when you log in again, it turns back on.",
    },
    "flash_deactivated": {
        "ca": "Has desactivat el compte. Entra quan vulguis per tornar-lo a activar.",
        "es": "Has desactivado la cuenta. Entra cuando quieras para volver a activarla.",
        "en": "Your account is deactivated. Log in whenever you like to turn it back on.",
    },
    "delete_title": {"ca": "Esborra el compte", "es": "Borrar la cuenta", "en": "Delete your account"},
    "delete_text": {
        "ca": "S'esborren per sempre el teu perfil, els registres, les previsions, les despeses i les visites.",
        "es": "Se borran para siempre tu perfil, los registros, las previsiones, los gastos y las visitas.",
        "en": "Your profile, check-ins, forecasts, expenses and visits are deleted for good.",
    },
    "delete_confirm_title": {
        "ca": "Segur que vols esborrar el compte?",
        "es": "¿Seguro que quieres borrar la cuenta?",
        "en": "Are you sure you want to delete your account?",
    },
    "delete_confirm_text": {
        "ca": "No es pot desfer. Si només vols fer una pausa, pots desactivar el compte a la configuració.",
        "es": "No se puede deshacer. Si solo quieres hacer una pausa, puedes desactivar la cuenta en la configuración.",
        "en": "This can't be undone. If you only want a break, you can deactivate your account in Settings instead.",
    },
    "delete_password": {
        "ca": "Escriu la contrasenya per confirmar-ho",
        "es": "Escribe la contraseña para confirmarlo",
        "en": "Enter your password to confirm",
    },
    "delete_check": {
        "ca": "Entenc que les meves dades no es podran recuperar.",
        "es": "Entiendo que mis datos no se podrán recuperar.",
        "en": "I understand my data can't be recovered.",
    },
    "delete_confirm_button": {"ca": "Esborra el compte per sempre", "es": "Borrar la cuenta para siempre", "en": "Delete my account for good"},
    "err_wrong_password": {"ca": "La contrasenya no és correcta.", "es": "La contraseña no es correcta.", "en": "That password isn't right."},
    "err_confirm_delete": {"ca": "Marca la casella per confirmar-ho.", "es": "Marca la casilla para confirmarlo.", "en": "Tick the box to confirm."},
    "flash_deleted": {
        "ca": "Hem esborrat el teu compte i totes les teves dades.",
        "es": "Hemos borrado tu cuenta y todos tus datos.",
        "en": "Your account and all your data have been deleted.",
    },

    # Home (logged in)
    "hello": {"ca": "Hola, {name}!", "es": "¡Hola, {name}!", "en": "Hi, {name}!"},

    # Streak: days in a row with a check-in
    "streak_one": {"ca": "dia seguit", "es": "día seguido", "en": "day in a row"},
    "streak_many": {"ca": "dies seguits", "es": "días seguidos", "en": "days in a row"},
    "streak_keep": {
        "ca": "Fes-lo avui per no perdre la ratxa!",
        "es": "¡Hazlo hoy para no perder la racha!",
        "en": "Do it today to keep your streak!",
    },
    "streak_welcome_keep": {
        "ca": "Portes {n} dies seguits fent el registre. Fes el d'avui per mantenir la ratxa!",
        "es": "Llevas {n} días seguidos haciendo el registro. ¡Haz el de hoy para mantener la racha!",
        "en": "You've checked in {n} days in a row. Do today's to keep your streak going!",
    },
    "streak_welcome_done": {
        "ca": "Portes {n} dies seguits fent el registre. Molt bé!",
        "es": "Llevas {n} días seguidos haciendo el registro. ¡Muy bien!",
        "en": "You've checked in {n} days in a row. Well done!",
    },

    # Home: how do you feel today
    "today_title": {"ca": "Com et trobes avui?", "es": "¿Cómo te encuentras hoy?", "en": "How are you feeling today?"},
    "today_intro": {
        "ca": "Sis preguntes ràpides sobre el teu dia. Ens ajuden a preveure com et trobaràs demà.",
        "es": "Seis preguntas rápidas sobre tu día. Nos ayudan a prever cómo te encontrarás mañana.",
        "en": "Six quick questions about your day. They help us predict how you'll feel tomorrow.",
    },
    "q_score": {"ca": "En general, com et trobes?", "es": "En general, ¿cómo te encuentras?", "en": "Overall, how do you feel?"},
    "q_fatigue": {"ca": "Quanta fatiga has tingut?", "es": "¿Cuánta fatiga has tenido?", "en": "How much fatigue have you had?"},
    "q_fatigue_low": {"ca": "Gens", "es": "Nada", "en": "None"},
    "q_fatigue_high": {"ca": "Molta", "es": "Mucha", "en": "A lot"},
    "q_sleep": {"ca": "Com has dormit aquesta nit?", "es": "¿Cómo has dormido esta noche?", "en": "How did you sleep last night?"},
    "q_sleep_low": {"ca": "Molt malament", "es": "Muy mal", "en": "Very badly"},
    "q_sleep_high": {"ca": "Molt bé", "es": "Muy bien", "en": "Very well"},
    "q_stress": {"ca": "Quant estrès has tingut?", "es": "¿Cuánto estrés has tenido?", "en": "How stressed have you been?"},
    "q_stress_low": {"ca": "Gens", "es": "Nada", "en": "Not at all"},
    "q_stress_high": {"ca": "Molt", "es": "Mucho", "en": "Very"},
    "q_activity": {"ca": "Quanta activitat física has fet?", "es": "¿Cuánta actividad física has hecho?", "en": "How much physical activity have you done?"},
    "q_activity_low": {"ca": "Gens", "es": "Nada", "en": "None"},
    "q_activity_high": {"ca": "Molt intensa", "es": "Muy intensa", "en": "Very intense"},
    "q_impact": {
        "ca": "Quant t'han afectat els símptomes en el dia a dia?",
        "es": "¿Cuánto te han afectado los síntomas en el día a día?",
        "en": "How much have your symptoms affected your day?",
    },
    "q_impact_low": {"ca": "Gens", "es": "Nada", "en": "Not at all"},
    "q_impact_high": {"ca": "Molt", "es": "Mucho", "en": "A lot"},
    "today_low": {"ca": "Molt malament", "es": "Muy mal", "en": "Very bad"},
    "today_high": {"ca": "Molt bé", "es": "Muy bien", "en": "Very good"},
    "today_save": {"ca": "Desa", "es": "Guardar", "en": "Save"},
    "checkin_start": {"ca": "Comença", "es": "Empezar", "en": "Start"},
    "checkin_change": {"ca": "Canvia les respostes", "es": "Cambiar las respuestas", "en": "Change your answers"},
    "today_pending": {"ca": "Pendent", "es": "Pendiente", "en": "To do"},
    "today_score_label": {"ca": "Avui et trobes", "es": "Hoy te encuentras", "en": "Today you feel"},
    "step_count": {"ca": "Pregunta {n} de {total}", "es": "Pregunta {n} de {total}", "en": "Question {n} of {total}"},
    "next": {"ca": "Següent", "es": "Siguiente", "en": "Next"},
    "back": {"ca": "Enrere", "es": "Atrás", "en": "Back"},
    "previous": {"ca": "Anterior", "es": "Anterior", "en": "Previous"},
    "slider_hint": {
        "ca": "Arrossega el cercle o fes servir les fletxes del teclat.",
        "es": "Arrastra el círculo o usa las flechas del teclado.",
        "en": "Drag the circle or use the arrow keys.",
    },
    "band_quality_1": {"ca": "Molt malament", "es": "Muy mal", "en": "Very bad"},
    "band_quality_2": {"ca": "Malament", "es": "Mal", "en": "Bad"},
    "band_quality_3": {"ca": "Regular", "es": "Regular", "en": "So-so"},
    "band_quality_4": {"ca": "Bé", "es": "Bien", "en": "Good"},
    "band_quality_5": {"ca": "Molt bé", "es": "Muy bien", "en": "Very good"},
    "band_amount_1": {"ca": "Gens", "es": "Nada", "en": "None"},
    "band_amount_2": {"ca": "Poc", "es": "Poco", "en": "A little"},
    "band_amount_3": {"ca": "Ni poc ni molt", "es": "Ni poco ni mucho", "en": "Some"},
    "band_amount_4": {"ca": "Bastant", "es": "Bastante", "en": "Quite a lot"},
    "band_amount_5": {"ca": "Molt", "es": "Mucho", "en": "A lot"},
    "flash_checkin_streak": {
        "ca": "Gràcies! Ja portes {n} dies seguits fent el registre. Continua així!",
        "es": "¡Gracias! Ya llevas {n} días seguidos haciendo el registro. ¡Sigue así!",
        "en": "Thanks! That's {n} days in a row of check-ins. Keep it up!",
    },
    "flash_checkin_saved": {
        "ca": "Gràcies! Hem desat com et trobes avui.",
        "es": "¡Gracias! Hemos guardado cómo te encuentras hoy.",
        "en": "Thanks! We've saved how you feel today.",
    },
    "flash_checkin_invalid": {
        "ca": "Respon totes les preguntes.",
        "es": "Responde todas las preguntas.",
        "en": "Please answer all the questions.",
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
    "status_fair": {"ca": "Dia regular", "es": "Día regular", "en": "Fair day"},
    "status_hard": {"ca": "Dia difícil", "es": "Día difícil", "en": "Hard day"},
    # Tomorrow in one sentence (forecast.explain): "{weather}, but {reason}, so {outcome}."
    "outlook_plain": {
        "ca": "{weather} i, pel que has registrat aquests últims dies, {outcome}",
        "es": "{weather} y, por lo que has registrado estos últimos días, {outcome}",
        "en": "{weather} and, from what you've logged these last few days, {outcome}",
    },
    "outlook_plain_noweather": {
        "ca": "pel que has registrat aquests últims dies, {outcome}",
        "es": "por lo que has registrado estos últimos días, {outcome}",
        "en": "from what you've logged these last few days, {outcome}",
    },
    "outlook_reason": {
        "ca": "{weather}, però {reason}, així que {outcome}",
        "es": "{weather}, pero {reason}, así que {outcome}",
        "en": "{weather}, but {reason}, so {outcome}",
    },
    "outlook_reason_noweather": {
        "ca": "{reason}, així que {outcome}",
        "es": "{reason}, así que {outcome}",
        "en": "{reason}, so {outcome}",
    },
    "outcome_good": {
        "ca": "creiem que et trobaràs bé.",
        "es": "creemos que te encontrarás bien.",
        "en": "we think you'll feel good.",
    },
    "outcome_fair": {
        "ca": "potser et costarà una mica més.",
        "es": "quizá te cueste un poco más.",
        "en": "it might be a bit harder.",
    },
    "outcome_hard": {
        "ca": "pot ser un dia difícil.",
        "es": "puede ser un día difícil.",
        "en": "it could be a hard day.",
    },
    "sky_sunny": {
        "ca": "Demà farà sol",
        "es": "Mañana hará sol",
        "en": "Tomorrow will be sunny",
    },
    "sky_partly": {
        "ca": "Demà hi haurà sol i núvols",
        "es": "Mañana habrá sol y nubes",
        "en": "Tomorrow will be partly cloudy",
    },
    "sky_cloudy": {
        "ca": "Demà estarà ennuvolat",
        "es": "Mañana estará nublado",
        "en": "Tomorrow will be cloudy",
    },
    "sky_rain": {
        "ca": "Demà plourà",
        "es": "Mañana lloverá",
        "en": "It'll rain tomorrow",
    },
    "sky_snow": {
        "ca": "Demà nevarà",
        "es": "Mañana nevará",
        "en": "It'll snow tomorrow",
    },
    "sky_storm": {
        "ca": "Demà hi haurà tempesta",
        "es": "Mañana habrá tormenta",
        "en": "There'll be storms tomorrow",
    },
    "why_fatigue": {
        "ca": "aquests últims dies has notat molta fatiga",
        "es": "estos últimos días has notado mucha fatiga",
        "en": "you've been very tired these last few days",
    },
    "why_sleep": {
        "ca": "aquests últims dies no has descansat bé",
        "es": "estos últimos días no has descansado bien",
        "en": "you haven't slept well these last few days",
    },
    "why_stress": {
        "ca": "aquests últims dies has tingut molt d'estrès",
        "es": "estos últimos días has tenido mucho estrés",
        "en": "you've been very stressed these last few days",
    },
    "why_activity": {
        "ca": "aquests últims dies has fet molta activitat física",
        "es": "estos últimos días has hecho mucha actividad física",
        "en": "you've been very active these last few days",
    },
    "why_impact": {
        "ca": "aquests últims dies els símptomes t'han afectat molt",
        "es": "estos últimos días los síntomas te han afectado mucho",
        "en": "your symptoms have affected you a lot these last few days",
    },
    "why_temp_high": {
        "ca": "farà calor ({value} °C)",
        "es": "hará calor ({value} °C)",
        "en": "it'll be warm ({value} °C)",
    },
    "why_heat": {
        "ca": "farà molta calor ({value} °C)",
        "es": "hará mucho calor ({value} °C)",
        "en": "it'll be hot ({value} °C)",
    },
    "why_temp_rise": {
        "ca": "farà molta més calor que avui",
        "es": "hará mucho más calor que hoy",
        "en": "it'll be much warmer than today",
    },
    "why_temp_drop": {
        "ca": "farà molt més fred que avui",
        "es": "hará mucho más frío que hoy",
        "en": "it'll be much colder than today",
    },
    "why_humidity": {
        "ca": "hi haurà molta humitat",
        "es": "habrá mucha humedad",
        "en": "it'll be very humid",
    },
    "why_pressure": {
        "ca": "el temps canviarà de cop",
        "es": "el tiempo cambiará de golpe",
        "en": "the weather will change suddenly",
    },
    "why_daylight": {
        "ca": "les hores de llum canviaran força",
        "es": "las horas de luz cambiarán bastante",
        "en": "daylight hours will change a lot",
    },
    "tip_fair": {
        "ca": "Intenta no carregar-te gaire.",
        "es": "Intenta no cargarte demasiado.",
        "en": "Try not to take on too much.",
    },
    "tip_hard": {
        "ca": "Reserva temps per descansar i, si notes símptomes nous, consulta el teu equip mèdic.",
        "es": "Reserva tiempo para descansar y, si notas síntomas nuevos, consulta a tu equipo médico.",
        "en": "Set aside time to rest and, if you notice new symptoms, talk to your medical team.",
    },
    "tomorrow_need_data": {
        "ca": "Per fer la previsió necessitem que omplis el registre durant 5 dies. Ara en tens {n} de 5.",
        "es": "Para hacer la previsión necesitamos que rellenes el registro durante 5 días. Ahora tienes {n} de 5.",
        "en": "To make a forecast we need 5 days of check-ins. You have {n} of 5 so far.",
    },
    "tomorrow_no_weather": {
        "ca": "Ara mateix no podem obtenir la previsió del temps. Torna-ho a provar d'aquí a una estona.",
        "es": "Ahora mismo no podemos obtener la previsión del tiempo. Vuelve a probarlo dentro de un rato.",
        "en": "We can't get the weather forecast right now. Please try again in a while.",
    },

    # Home: history
    "history_title": {"ca": "El teu històric", "es": "Tu historial", "en": "Your history"},
    "history_intro": {
        "ca": "Des del {date}. Com més amunt és la línia, millor et vas trobar.",
        "es": "Desde el {date}. Cuanto más arriba está la línea, mejor te encontraste.",
        "en": "Since {date}. The higher the line, the better you felt.",
    },
    "series_felt": {"ca": "Com et vas trobar", "es": "Cómo te encontraste", "en": "How you felt"},
    "series_predicted": {"ca": "Previsió", "es": "Previsión", "en": "Forecast"},
    "stat_average": {"ca": "Com t'has trobat de mitjana", "es": "Cómo te has encontrado de media", "en": "Your average"},
    "chart_label": {
        "ca": "Gràfic de com t'has trobat cada dia comparat amb la previsió. Fes servir les fletxes per anar dia a dia.",
        "es": "Gráfico de cómo te has encontrado cada día comparado con la previsión. Usa las flechas para ir día a día.",
        "en": "Chart of how you felt each day compared with the forecast. Use the arrow keys to move day by day.",
    },
    "col_date": {"ca": "Data", "es": "Fecha", "en": "Date"},
    "history_empty": {
        "ca": "Encara no hi ha dades. Quan registris com et trobes cada dia, aquí veuràs com evoluciones.",
        "es": "Todavía no hay datos. Cuando registres cómo te encuentras cada día, aquí verás cómo evolucionas.",
        "en": "No data yet. Once you log how you feel each day, you'll see how you're doing here.",
    },

    # Hidden cost calculator
    "costs_title": {"ca": "Cost ocult", "es": "Coste oculto", "en": "Hidden cost"},
    "costs_intro": {
        "ca": "Les despeses que pagues mentre esperes que et resolguin l'ajut públic.",
        "es": "Los gastos que pagas mientras esperas a que te resuelvan la ayuda pública.",
        "en": "The expenses you pay while you wait for your public support to be approved.",
    },
    "costs_open": {"ca": "Obre la calculadora", "es": "Abrir la calculadora", "en": "Open the calculator"},
    "aid_title": {"ca": "La teva sol·licitud d'ajut", "es": "Tu solicitud de ayuda", "en": "Your support application"},
    "aid_applied": {"ca": "Data de sol·licitud", "es": "Fecha de solicitud", "en": "Application date"},
    "aid_resolved": {"ca": "Data de resolució", "es": "Fecha de resolución", "en": "Decision date"},
    "aid_resolved_hint": {
        "ca": "Deixa-ho en blanc si encara esperes la resposta.",
        "es": "Déjalo en blanco si todavía esperas la respuesta.",
        "en": "Leave it empty if you're still waiting.",
    },
    "aid_save": {"ca": "Desa les dates", "es": "Guardar las fechas", "en": "Save dates"},
    "aid_missing": {
        "ca": "Indica quan vas demanar l'ajut i calcularem quant t'ha costat l'espera.",
        "es": "Indica cuándo pediste la ayuda y calcularemos cuánto te ha costado la espera.",
        "en": "Tell us when you applied and we'll work out what the wait has cost you.",
    },
    "result_total": {"ca": "Cost abans de rebre l'ajut", "es": "Coste antes de recibir la ayuda", "en": "Cost before receiving support"},
    "result_days": {"ca": "Dies d'espera", "es": "Días de espera", "en": "Days waiting"},
    "result_waiting": {
        "ca": "Encara esperes la resposta: comptem fins avui.",
        "es": "Todavía esperas la respuesta: contamos hasta hoy.",
        "en": "You're still waiting for an answer, so we count up to today.",
    },
    "by_category": {"ca": "Per tipus de despesa", "es": "Por tipo de gasto", "en": "By type of expense"},
    "expense_add_title": {"ca": "Afegeix una despesa", "es": "Añade un gasto", "en": "Add an expense"},
    "expense_category": {"ca": "Tipus", "es": "Tipo", "en": "Type"},
    "expense_amount": {"ca": "Import (€)", "es": "Importe (€)", "en": "Amount (€)"},
    "col_amount": {"ca": "Import", "es": "Importe", "en": "Amount"},
    "expense_add": {"ca": "Afegeix", "es": "Añadir", "en": "Add"},
    "expenses_title": {"ca": "Les teves despeses", "es": "Tus gastos", "en": "Your expenses"},
    "expenses_empty": {"ca": "Encara no has afegit cap despesa.", "es": "Todavía no has añadido ningún gasto.", "en": "You haven't added any expenses yet."},
    "delete": {"ca": "Esborra", "es": "Borrar", "en": "Delete"},
    "delete_expense_label": {
        "ca": "Esborra la despesa de {amount} del {date}",
        "es": "Borrar el gasto de {amount} del {date}",
        "en": "Delete the {amount} expense from {date}",
    },
    "choose": {"ca": "Tria una opció", "es": "Elige una opción", "en": "Choose an option"},
    "cat_terapia": {"ca": "Teràpia", "es": "Terapia", "en": "Therapy"},
    "cat_medicacio": {"ca": "Medicació", "es": "Medicación", "en": "Medication"},
    "cat_desplacament": {"ca": "Desplaçaments", "es": "Desplazamientos", "en": "Travel"},
    "cat_adaptacio": {"ca": "Adaptació de la llar", "es": "Adaptación del hogar", "en": "Home adaptations"},
    "cat_cures": {"ca": "Cures i assistència", "es": "Cuidados y asistencia", "en": "Care and assistance"},
    "cat_altres": {"ca": "Altres", "es": "Otros", "en": "Other"},
    "flash_expense_added": {"ca": "Despesa afegida.", "es": "Gasto añadido.", "en": "Expense added."},
    "flash_expense_deleted": {"ca": "Despesa esborrada.", "es": "Gasto borrado.", "en": "Expense deleted."},
    "flash_aid_saved": {"ca": "Dates desades.", "es": "Fechas guardadas.", "en": "Dates saved."},
    "err_choose": {"ca": "Tria una opció.", "es": "Elige una opción.", "en": "Choose an option."},
    "err_amount": {
        "ca": "Escriu un import més gran que 0, per exemple 25,50.",
        "es": "Escribe un importe mayor que 0, por ejemplo 25,50.",
        "en": "Enter an amount greater than 0, for example 25.50.",
    },
    "err_date_not_future": {"ca": "La data no pot ser futura.", "es": "La fecha no puede ser futura.", "en": "The date can't be in the future."},
    "err_resolved_before": {
        "ca": "La resolució no pot ser anterior a la sol·licitud.",
        "es": "La resolución no puede ser anterior a la solicitud.",
        "en": "The decision date can't be before the application date.",
    },

    # Visits to the doctor (handle_visits.py)
    "visits_title": {
        "ca": "Visites mèdiques",
        "es": "Visitas médicas",
        "en": "Doctor visits",
    },
    "visits_intro": {
        "ca": "Apunta les visites amb el teu equip mèdic per tenir-les a mà a la propera consulta.",
        "es": "Apunta las visitas con tu equipo médico para tenerlas a mano en la próxima consulta.",
        "en": "Note down your visits with your medical team, so you have them to hand at the next appointment.",
    },
    "visits_card_intro": {
        "ca": "Apunta les visites al metge i què et van dir, i mira-les en un calendari.",
        "es": "Apunta las visitas al médico y qué te dijeron, y míralas en un calendario.",
        "en": "Note down your doctor visits and what you were told, and see them on a calendar.",
    },
    "visits_open": {
        "ca": "Obre les visites",
        "es": "Abrir las visitas",
        "en": "Open your visits",
    },
    "visit_add_title": {
        "ca": "Afegeix una visita",
        "es": "Añadir una visita",
        "en": "Add a visit",
    },
    "visit_kind": {
        "ca": "Amb qui",
        "es": "Con quién",
        "en": "Who you saw",
    },
    "visit_notes": {
        "ca": "Notes",
        "es": "Notas",
        "en": "Notes",
    },
    "visit_notes_hint": {
        "ca": "Opcional. Per exemple: què et van dir, canvis de medicació, proves pendents o la propera visita.",
        "es": "Opcional. Por ejemplo: qué te dijeron, cambios de medicación, pruebas pendientes o la próxima visita.",
        "en": "Optional. For example: what they told you, medication changes, pending tests or your next appointment.",
    },
    "visit_add": {
        "ca": "Afegeix la visita",
        "es": "Añadir la visita",
        "en": "Add visit",
    },
    "visits_list_title": {
        "ca": "Les teves visites",
        "es": "Tus visitas",
        "en": "Your visits",
    },
    "visits_empty": {
        "ca": "Encara no has apuntat cap visita.",
        "es": "Todavía no has apuntado ninguna visita.",
        "en": "You haven't noted any visits yet.",
    },
    "flash_visit_added": {
        "ca": "Visita afegida.",
        "es": "Visita añadida.",
        "en": "Visit added.",
    },
    "flash_visit_deleted": {
        "ca": "Visita esborrada.",
        "es": "Visita borrada.",
        "en": "Visit deleted.",
    },
    "delete_visit_label": {
        "ca": "Esborra la visita de {kind} del {date}",
        "es": "Borrar la visita de {kind} del {date}",
        "en": "Delete the {kind} visit from {date}",
    },
    "visit_neurologia": {"ca": "Neurologia", "es": "Neurología", "en": "Neurology"},
    "visit_capcalera": {"ca": "Medicina de família", "es": "Medicina de familia", "en": "Family doctor"},
    "visit_infermeria": {"ca": "Infermeria", "es": "Enfermería", "en": "Nursing"},
    "visit_fisioterapia": {"ca": "Fisioteràpia", "es": "Fisioterapia", "en": "Physiotherapy"},
    "visit_psicologia": {"ca": "Psicologia", "es": "Psicología", "en": "Psychology"},
    "visit_urgencies": {"ca": "Urgències", "es": "Urgencias", "en": "Emergency"},
    "visit_altres": {"ca": "Altres", "es": "Otros", "en": "Other"},
    "calendar_title": {"ca": "Calendari", "es": "Calendario", "en": "Calendar"},
    "calendar_month": {"ca": "{month} de {year}", "es": "{month} de {year}", "en": "{month} {year}"},
    "calendar_legend": {"ca": "Dia amb visita", "es": "Día con visita", "en": "Day with a visit"},
    "month_prev": {"ca": "Mes anterior", "es": "Mes anterior", "en": "Previous month"},
    "month_next": {"ca": "Mes següent", "es": "Mes siguiente", "en": "Next month"},
    "month_1": {"ca": "gener", "es": "enero", "en": "January"},
    "month_2": {"ca": "febrer", "es": "febrero", "en": "February"},
    "month_3": {"ca": "març", "es": "marzo", "en": "March"},
    "month_4": {"ca": "abril", "es": "abril", "en": "April"},
    "month_5": {"ca": "maig", "es": "mayo", "en": "May"},
    "month_6": {"ca": "juny", "es": "junio", "en": "June"},
    "month_7": {"ca": "juliol", "es": "julio", "en": "July"},
    "month_8": {"ca": "agost", "es": "agosto", "en": "August"},
    "month_9": {"ca": "setembre", "es": "septiembre", "en": "September"},
    "month_10": {"ca": "octubre", "es": "octubre", "en": "October"},
    "month_11": {"ca": "novembre", "es": "noviembre", "en": "November"},
    "month_12": {"ca": "desembre", "es": "diciembre", "en": "December"},
    "weekday_1": {"ca": "Dl", "es": "L", "en": "Mo"},
    "weekday_2": {"ca": "Dt", "es": "M", "en": "Tu"},
    "weekday_3": {"ca": "Dc", "es": "X", "en": "We"},
    "weekday_4": {"ca": "Dj", "es": "J", "en": "Th"},
    "weekday_5": {"ca": "Dv", "es": "V", "en": "Fr"},
    "weekday_6": {"ca": "Ds", "es": "S", "en": "Sa"},
    "weekday_7": {"ca": "Dg", "es": "D", "en": "Su"},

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
}


def current_language():
    if has_request_context() and getattr(g, "lang", None) in LANGUAGES:
        return g.lang
    return DEFAULT_LANGUAGE


def format_number(value):
    """6.5 -> "6,5" in Catalan and Spanish, "6.5" in English. Whole numbers have no decimals."""
    text = f"{value:.1f}".removesuffix(".0")
    return text if current_language() == "en" else text.replace(".", ",")


def format_money(amount):
    """1234.5 -> "1.234,50 €" in Catalan and Spanish, "€1,234.50" in English."""
    text = f"{amount:,.2f}"
    if current_language() == "en":
        return f"€{text}"
    return text.replace(",", " ").replace(".", ",").replace(" ", ".") + " €"


def t(key, **values):
    """Returns the text for `key` in the current language (the key itself if it's missing)."""
    texts = STRINGS.get(key)
    if texts is None:
        return key
    text = texts.get(current_language()) or texts[DEFAULT_LANGUAGE]
    return text.format(**values) if values else text
