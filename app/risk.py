from dataclasses import dataclass, asdict
from typing import Sequence

# El component "frozen" fa que la dataclass sigui immutable, així no es poden actualitzar per error 
# els seus valors en funció del dia.

@dataclass(frozen=True)
class DiaHistoric: # Tipus que emmagatzema els valors necessaris per fer les prediccions
    fatigue: float
    sleep: float
    stress: float
    activity: float
    impact: float
    tmax: float
    pressure: float
    daylight: float

@dataclass(frozen=True)
class PrevisioDema: # Tipus, recull els inputs proveïts per Open Meteo. 
    tmax: float
    humidity: float
    pressure: float
    daylight: float


@dataclass(frozen=True)
class Resultat: #Tipus que recull la puntuació del dia seguent, el classifica("Bo"/"Dolent") i exposa les raons. 
    score: float
    classificacio: str
    motius: list[str]


def part_positiva(x: float) -> float: 
    """[x]+ = max(x, 0), per a que no quedi negatiu en aplicar Pos(F - 5) on F és menor que 5, per exemple"""
    return max(x, 0.0)


def format(x: float) -> str:
    """7.5 -> '7,5', 10.0 -> '10'. Canvi de format, adapta per l'output dels motius. """
    return f"{round(x, 2):g}".replace(".", ",")


def prediu_dema(ultims_5_dies: Sequence[DiaHistoric],previsio_dema: PrevisioDema,) -> Resultat:
    if len(ultims_5_dies) < 5:
        raise ValueError("Calen almenys 5 dies per a iniciar les prediccions!")

    # Mitjanes dels 5 dies
    n = len(ultims_5_dies)
    F = sum(d.fatigue for d in ultims_5_dies) / n
    S = sum(d.sleep for d in ultims_5_dies) / n
    E = sum(d.stress for d in ultims_5_dies) / n
    A = sum(d.activity for d in ultims_5_dies) / n
    I = sum(d.impact for d in ultims_5_dies) / n
    L = sum(d.daylight for d in ultims_5_dies) / n

    # Dades d'avui (últim dia) i previsió de demà
    avui = ultims_5_dies[-1]
    t = previsio_dema.tmax
    h = previsio_dema.humidity
    p = previsio_dema.pressure
    ll = previsio_dema.daylight

    # Diferències
    dt = t - avui.tmax
    dp = p - avui.pressure
    dl = ll - L

    # Cada terme de la fórmula: (punts, text)
    termes: list[tuple[float, str]] = [
        (10 * part_positiva(F - 3), "Fatiga elevada els últims 5 dies"),
        (10 * part_positiva(3 - S), "Son poc reparador els últims 5 dies"),
        (7.5 * part_positiva(E - 3), "Estrès elevat els últims 5 dies"),
        (5 * part_positiva(A - 4), "Activitat molt intensa els últims 5 dies"),
        (10 * part_positiva(I - 3), "Impacte alt els últims 5 dies"),
    ]

    if 27 <= t < 30:
        termes.append((5, f"Temperatura prevista alta de {format(t)} °C"))
    if t >= 30:
        termes.append((10, f"Calor prevista de {format(t)} °C"))
    if dt >= 5:
        termes.append((10, f"Pujada de temperatura prevista de {format(dt)} °C"))
    if dt <= -5:
        termes.append((10, f"Baixada de temperatura prevista de {format(-dt)} °C"))
    if h >= 70:
        termes.append((5, f"Humitat prevista alta ({format(h)} %)"))
    if abs(dp) >= 8:
        termes.append((5, f"Canvi de pressió previst de {format(abs(dp))} hPa"))
    if abs(dl) >= 1.5:
        termes.append((2, f"Hores de llum diferents de la mitjana ({format(abs(dl))} h)"))

    # Puntuació total (màxim 100)
    total = 0.0
    for punts, _ in termes:
        total += punts
    score = round(min(100.0, total), 2)

    # Classificació
    if score < 30:
        classificacio = "Risc baix —> Dia probablement estable"
    elif score < 60:
        classificacio = "Risc moderat —> Val la pena planificar amb més marge"
    else:
        classificacio = "Risc alt —> Possible dia de més impacte"

    # Els 3 factors que més punts aporten
    amb_punts = [terme for terme in termes if terme[0] > 0]
    amb_punts.sort(key=puntuacio_terme, reverse=True)
    motius: list[str] = []
    for punts, text in amb_punts[:3]:
        motius.append(f"{text} (+{format(round(punts, 2))})")

    return Resultat(score=score, classificacio=classificacio, motius=motius)


def puntuacio_terme(terme: tuple[float, str]) -> float:
    return terme[0]
