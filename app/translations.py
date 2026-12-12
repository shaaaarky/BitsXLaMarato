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
    "large_text_on": {"ca": "Activa el text gran", "es": "Activar el texto grande", "en": "Turn on large text"},
    "large_text_off": {"ca": "Desactiva el text gran", "es": "Desactivar el texto grande", "en": "Turn off large text"},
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
        "ca": "Escala de 0 (molt malament) a 100 (molt bé).",
        "es": "Escala de 0 (muy mal) a 100 (muy bien).",
        "en": "Scale from 0 (very bad) to 100 (very good).",
    },
    "out_of_100": {"ca": "de 100", "es": "de 100", "en": "out of 100"},
    "points_unit": {"ca": "punts", "es": "puntos", "en": "points"},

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
    "checkin_done": {
        "ca": "Ja has fet el registre d'avui: et trobes un {score} de 100.",
        "es": "Ya has hecho el registro de hoy: te encuentras un {score} de 100.",
        "en": "You've done today's check-in: you feel {score} out of 100.",
    },
    "step_count": {"ca": "Pregunta {n} de {total}", "es": "Pregunta {n} de {total}", "en": "Question {n} of {total}"},
    "next": {"ca": "Següent", "es": "Siguiente", "en": "Next"},
    "back": {"ca": "Enrere", "es": "Atrás", "en": "Back"},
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
    "tomorrow_why": {"ca": "Per què?", "es": "¿Por qué?", "en": "Why?"},
    "tomorrow_no_reasons": {
        "ca": "Ni els teus registres ni el temps fan pensar en un dia difícil.",
        "es": "Ni tus registros ni el tiempo hacen pensar en un día difícil.",
        "en": "Neither your check-ins nor the weather point to a hard day.",
    },
    "tomorrow_weather": {
        "ca": "Temps previst: màxima de {tmax} °C, humitat del {humidity} % i pressió de {pressure} hPa.",
        "es": "Tiempo previsto: máxima de {tmax} °C, humedad del {humidity} % y presión de {pressure} hPa.",
        "en": "Weather forecast: high of {tmax} °C, {humidity}% humidity and {pressure} hPa pressure.",
    },
    "reason_fatigue": {"ca": "Fatiga elevada els últims 5 dies", "es": "Fatiga elevada los últimos 5 días", "en": "High fatigue over the last 5 days"},
    "reason_sleep": {"ca": "Son poc reparador els últims 5 dies", "es": "Sueño poco reparador los últimos 5 días", "en": "Poor sleep over the last 5 days"},
    "reason_stress": {"ca": "Estrès elevat els últims 5 dies", "es": "Estrés elevado los últimos 5 días", "en": "High stress over the last 5 days"},
    "reason_activity": {"ca": "Activitat molt intensa els últims 5 dies", "es": "Actividad muy intensa los últimos 5 días", "en": "Very intense activity over the last 5 days"},
    "reason_impact": {"ca": "Els símptomes t'han afectat molt els últims 5 dies", "es": "Los síntomas te han afectado mucho los últimos 5 días", "en": "Symptoms have affected you a lot over the last 5 days"},
    "reason_temp_high": {"ca": "Temperatura alta prevista ({value} °C)", "es": "Temperatura alta prevista ({value} °C)", "en": "High temperature forecast ({value} °C)"},
    "reason_heat": {"ca": "Calor prevista ({value} °C)", "es": "Calor prevista ({value} °C)", "en": "Heat forecast ({value} °C)"},
    "reason_temp_rise": {"ca": "La temperatura pujarà {value} °C", "es": "La temperatura subirá {value} °C", "en": "Temperature will rise by {value} °C"},
    "reason_temp_drop": {"ca": "La temperatura baixarà {value} °C", "es": "La temperatura bajará {value} °C", "en": "Temperature will drop by {value} °C"},
    "reason_humidity": {"ca": "Humitat alta prevista ({value} %)", "es": "Humedad alta prevista ({value} %)", "en": "High humidity forecast ({value}%)"},
    "reason_pressure": {"ca": "La pressió atmosfèrica canviarà {value} hPa", "es": "La presión atmosférica cambiará {value} hPa", "en": "Air pressure will change by {value} hPa"},
    "reason_daylight": {"ca": "Hores de llum diferents de l'habitual ({value} h)", "es": "Horas de luz distintas de lo habitual ({value} h)", "en": "Daylight hours different from usual ({value} h)"},

    # Home: history
    "history_title": {"ca": "El teu històric", "es": "Tu historial", "en": "Your history"},
    "history_intro": {
        "ca": "Com t'has trobat des que vas crear el perfil ({date}), comparat amb com crèiem que et trobaries.",
        "es": "Cómo te has encontrado desde que creaste el perfil ({date}), comparado con cómo creíamos que te encontrarías.",
        "en": "How you've felt since you created your profile ({date}), compared with how we thought you'd feel.",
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
