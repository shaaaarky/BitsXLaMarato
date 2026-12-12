"""Prototip: seguiment de símptomes, predicció interpretable i cost ocult.

Execució:  streamlit run app.py
Requisits: pip install streamlit pandas numpy scikit-learn
"""

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


# =============================================================
# 1. CONSTANTS (config)
# =============================================================

COLUMNES_REGISTRE = ["data", "simptomes", "fatiga", "son", "estres", "activitat"]
FACTORS_PERSONALS = ["son", "estres", "activitat"]
FACTORS_AMBIENTALS = ["temperatura", "humitat", "pressio", "canvi_temperatura"]
FACTORS = FACTORS_PERSONALS + FACTORS_AMBIENTALS

LLINDAR_SIMPTOMES_INTENSOS = 6  # a partir d'aquí el dia es considera "difícil"
COLUMNES_IDENTIFICATIVES = ["nom", "email"]


# =============================================================
# 2. DADES: sintètiques ara, CSV reals més endavant
# =============================================================

def generar_meteo(dies=120, llavor=1):
    """Crea meteorologia sintètica (substituir per pd.read_csv('meteo.csv'))."""
    generador = np.random.default_rng(llavor)
    dates = pd.date_range(end=pd.Timestamp.today().normalize(), periods=dies)
    return pd.DataFrame({
        "data": dates,
        "temperatura": 18 + 8 * np.sin(np.linspace(0, 6, dies)) + generador.normal(0, 2, dies),
        "humitat": generador.uniform(30, 90, dies),
        "pressio": generador.normal(1015, 8, dies),
    })


def afegir_canvi_temperatura(meteo):
    """Afegeix el canvi brusc: diferència (en valor absolut) amb el dia anterior."""
    meteo = meteo.copy()
    meteo["canvi_temperatura"] = meteo["temperatura"].diff().abs().fillna(0)
    return meteo


def carregar_meteo():
    """Retorna la meteorologia llesta per fer servir."""
    return afegir_canvi_temperatura(generar_meteo())


def generar_registres(meteo, llavor=2):
    """Crea registres diaris on els símptomes depenen una mica de la meteo i del son."""
    generador = np.random.default_rng(llavor)
    dies = len(meteo)
    son = generador.normal(7, 1.2, dies).clip(3, 10)
    estres = generador.integers(0, 11, dies)
    activitat = generador.integers(0, 90, dies)

    simptomes = (
        4
        + 0.6 * meteo["canvi_temperatura"]
        - 0.4 * (son - 7)
        + 0.3 * (estres - 5)
        + generador.normal(0, 1, dies)
    )
    simptomes = simptomes.clip(0, 10).round()
    fatiga = (simptomes + generador.normal(0, 1, dies)).clip(0, 10).round()

    return pd.DataFrame({
        "data": meteo["data"],
        "simptomes": simptomes,
        "fatiga": fatiga,
        "son": son.round(1),
        "estres": estres,
        "activitat": activitat,
    })


def generar_despeses(meteo, llavor=3):
    """Crea despeses sintètiques (teràpies, desplaçaments, adaptacions, cures)."""
    generador = np.random.default_rng(llavor)
    conceptes = ["Teràpia", "Desplaçament", "Adaptació de la llar", "Cures"]
    quantitat = 25
    return pd.DataFrame({
        "data": generador.choice(meteo["data"], quantitat),
        "concepte": generador.choice(conceptes, quantitat),
        "import_eur": generador.uniform(10, 120, quantitat).round(2),
    }).sort_values("data").reset_index(drop=True)


# =============================================================
# 3. REGISTRE DIARI
# =============================================================

def afegir_registre(registres, nou_registre):
    """Afegeix una fila al registre (anonimitzada) i la retorna."""
    nou_registre = anonimitzar(pd.DataFrame([nou_registre]))
    return pd.concat([registres, nou_registre], ignore_index=True)


# =============================================================
# 4. PREDICCIÓ INTERPRETABLE
# =============================================================

def preparar_dades(registres, meteo):
    """Uneix registres i meteo per data i crea la columna objectiu."""
    dades = registres.merge(meteo, on="data", how="inner")
    dades["dia_dificil"] = (dades["simptomes"] >= LLINDAR_SIMPTOMES_INTENSOS).astype(int)
    return dades


def entrenar_model(dades):
    """Entrena una regressió logística. Retorna None si no hi ha prou varietat."""
    if dades["dia_dificil"].nunique() < 2 or len(dades) < 20:
        return None
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(dades[FACTORS], dades["dia_dificil"])
    return model


def predir_risc(model, condicions):
    """Retorna la probabilitat (0-1) d'un dia difícil amb les condicions donades."""
    fila = pd.DataFrame([condicions])[FACTORS]
    return model.predict_proba(fila)[0][1]


def explicar_factors(model):
    """Mostra com influeix cada factor: positiu = augmenta el risc."""
    coeficients = model[-1].coef_[0]
    factors = pd.DataFrame({"factor": FACTORS, "influencia": coeficients})
    return factors.sort_values("influencia", ascending=False).reset_index(drop=True)


# =============================================================
# 5. COST OCULT
# =============================================================

def calcular_cost_ocult(despeses, data_sollicitud, data_resolucio):
    """Suma les despeses entre la sol·licitud i la resolució de l'ajut."""
    data_sollicitud = pd.Timestamp(data_sollicitud)
    data_resolucio = pd.Timestamp(data_resolucio)
    dins_del_periode = (despeses["data"] >= data_sollicitud) & (despeses["data"] <= data_resolucio)
    return despeses.loc[dins_del_periode, "import_eur"].sum()


# =============================================================
# 6. PRIVACITAT
# =============================================================

def demanar_consentiment():
    """Mostra el consentiment per categories a la barra lateral."""
    st.sidebar.header("Privacitat")
    return {
        "desar_simptomes": st.sidebar.checkbox("Desar els meus símptomes"),
        "usar_meteo": st.sidebar.checkbox("Creuar-los amb dades meteorològiques"),
        "compartir_recerca": st.sidebar.checkbox("Compartir dades anònimes amb la recerca"),
    }


def anonimitzar(dades):
    """Elimina les columnes que identifiquen la persona."""
    return dades.drop(columns=COLUMNES_IDENTIFICATIVES, errors="ignore")


# =============================================================
# 7. INTERFÍCIE
# =============================================================

def inicialitzar_estat():
    """Carrega les dades a la sessió només la primera vegada."""
    if "meteo" not in st.session_state:
        meteo = carregar_meteo()
        st.session_state["meteo"] = meteo
        st.session_state["registres"] = generar_registres(meteo)
        st.session_state["despeses"] = generar_despeses(meteo)


def pestanya_registre(consentiment):
    st.subheader("Registre diari (menys de 30 segons)")

    if not consentiment["desar_simptomes"]:
        st.info("Activa «Desar els meus símptomes» a la barra lateral per poder registrar.")
        return

    simptomes = st.slider("Símptomes (0 = cap, 10 = molt intensos)", 0, 10, 3)
    fatiga = st.slider("Fatiga", 0, 10, 3)
    son = st.number_input("Hores de son", 0.0, 14.0, 7.0, step=0.5)
    estres = st.slider("Estrès", 0, 10, 3)
    activitat = st.number_input("Minuts d'activitat física", 0, 300, 30, step=5)

    if st.button("Desar registre"):
        nou = {
            "data": pd.Timestamp.today().normalize(),
            "simptomes": simptomes,
            "fatiga": fatiga,
            "son": son,
            "estres": estres,
            "activitat": activitat,
        }
        st.session_state["registres"] = afegir_registre(st.session_state["registres"], nou)
        st.success("Registre desat!")

    st.line_chart(st.session_state["registres"].set_index("data")[["simptomes", "fatiga"]])


def pestanya_prediccio(consentiment):
    st.subheader("Predicció personalitzada")

    if not consentiment["usar_meteo"]:
        st.info("Activa «Creuar-los amb dades meteorològiques» a la barra lateral.")
        return

    dades = preparar_dades(st.session_state["registres"], st.session_state["meteo"])
    model = entrenar_model(dades)
    if model is None:
        st.warning("Calen més registres (mínim 20, amb dies bons i dies difícils).")
        return

    st.write("**Condicions previstes per a demà**")
    condicions = {
        "son": st.slider("Hores de son", 3.0, 10.0, 7.0, step=0.5),
        "estres": st.slider("Estrès previst", 0, 10, 4),
        "activitat": st.slider("Activitat prevista (min)", 0, 120, 30),
        "temperatura": st.slider("Temperatura (°C)", -5.0, 40.0, 20.0),
        "humitat": st.slider("Humitat (%)", 0, 100, 60),
        "pressio": st.slider("Pressió (hPa)", 980, 1040, 1015),
        "canvi_temperatura": st.slider("Canvi de temperatura respecte a avui (°C, sense signe)", 0.0, 10.0, 0.0),
    }

    risc = predir_risc(model, condicions)
    st.metric("Risc de dia difícil", f"{risc:.0%}")

    st.write("**Factors que més pesen** (positiu = augmenta el risc)")
    factors = explicar_factors(model)
    st.bar_chart(factors.set_index("factor"))


def pestanya_cost():
    st.subheader("Cost ocult")
    st.write("Despeses assumides mentre s'espera la resolució de l'ajut.")

    despeses = st.data_editor(st.session_state["despeses"], num_rows="dynamic")
    st.session_state["despeses"] = despeses

    data_sollicitud = st.date_input("Data de sol·licitud de l'ajut")
    data_resolucio = st.date_input("Data de resolució de l'ajut")

    if data_resolucio < data_sollicitud:
        st.error("La resolució no pot ser anterior a la sol·licitud.")
        return

    cost = calcular_cost_ocult(despeses, data_sollicitud, data_resolucio)
    dies_espera = (data_resolucio - data_sollicitud).days
    st.metric("Cost assumit abans de rebre l'ajut", f"{cost:.2f} €")
    st.caption(f"Dies d'espera: {dies_espera}")


def main():
    st.title("Seguiment de símptomes i cost ocult")
    st.caption("Prototip amb dades sintètiques. No substitueix el criteri mèdic.")

    inicialitzar_estat()
    consentiment = demanar_consentiment()

    tab_registre, tab_prediccio, tab_cost = st.tabs(["Registre", "Predicció", "Cost"])
    with tab_registre:
        pestanya_registre(consentiment)
    with tab_prediccio:
        pestanya_prediccio(consentiment)
    with tab_cost:
        pestanya_cost()


main()
