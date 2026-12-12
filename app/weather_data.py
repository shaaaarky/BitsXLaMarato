import json
import time
import urllib.request
from datetime import datetime

LAT = 41.3874
LON = 2.1686
INTERVAL_SEGONS = 15


def obtenir_dades_entorn(latitud: float, longitud: float) -> dict | None:
    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitud}&longitude={longitud}&"
        "current=temperature_2m,relative_humidity_2m,surface_pressure&"
        "hourly=temperature_2m&"
        "daily=daylight_duration,sunshine_duration&"
        "past_days=1&forecast_days=1&"
        "timezone=Europe%2FMadrid"
    )
    try:
        with urllib.request.urlopen(url, timeout=10) as resposta:
            dades = json.loads(resposta.read().decode("utf-8"))
            actual = dades["current"]
            horari = dades["hourly"]
            diari = dades["daily"]

            # Hora actual redondeada a la hora en punto para buscar en el historial
            hora_actual_prefix = actual["time"][:13] + ":00"
            hores = horari["time"]
            temps = horari["temperature_2m"]

            canvi_24h = None
            if hora_actual_prefix in hores:
                idx_ara = hores.index(hora_actual_prefix)
                if idx_ara >= 24:
                    temp_fa_24h = temps[idx_ara - 24]
                    canvi_24h = round(actual["temperature_2m"] - temp_fa_24h, 1)

            # Horas de luz del día actual (la API lo da en segundos)
            hores_llum = round(diari["daylight_duration"][-1] / 3600, 2)

            return {
                "temperatura": actual["temperature_2m"],
                "canvi_24h": canvi_24h,
                "humitat": actual["relative_humidity_2m"],
                "pressio": actual["surface_pressure"],
                "hores_llum": hores_llum,
                "hora_api": actual["time"].split("T")[1],
            }
    except Exception as e:
        hora = datetime.now().strftime("%H:%M:%S")
        print(f"[{hora}] Error de connexió: {e}")
        return None


def main() -> None:
    print("Iniciant monitor d'entorn - Requisit 2 (Prem Ctrl+C per aturar)...\n")
    darrera_lectura = None

    try:
        while True:
            info = obtenir_dades_entorn(LAT, LON)

            if info:
                lectura_actual = (
                    info["temperatura"],
                    info["humitat"],
                    info["pressio"],
                    info["hores_llum"],
                )

                if lectura_actual != darrera_lectura:
                    hora_local = datetime.now().strftime("%H:%M:%S")
                    signe = "+" if (info["canvi_24h"] or 0) > 0 else ""
                    text_canvi = (
                        f"{signe}{info['canvi_24h']}°C vs ahir"
                        if info["canvi_24h"] is not None
                        else "N/D"
                    )

                    print(
                        f"[{hora_local} | API {info['hora_api']}] "
                        f"Temp: {info['temperatura']}°C ({text_canvi}) | "
                        f"Humitat: {info['humitat']}% | "
                        f"Pressió: {info['pressio']} hPa | "
                        f"Hores de llum: {info['hores_llum']} h"
                    )
                    darrera_lectura = lectura_actual

            time.sleep(INTERVAL_SEGONS)

    except KeyboardInterrupt:
        print("\nMonitor aturat correctament.")


if __name__ == "__main__":
    main()
