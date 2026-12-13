# Weather from Open-Meteo (free, no API key needed).
#   - get_daily_weather(): what the forecasting model (risk.py) needs for each day:
#     max temperature, humidity, pressure and hours of daylight, from past days to tomorrow,
#     plus what the sky will be like, for the sentence on the home page.
#   - The live monitor from "Requisit 2" (written by wen14c) is now a command:
#       flask --app app weather

import json
import time
import urllib.request
from datetime import date, datetime

import click

# Barcelona. When users can choose their city, pass their coordinates instead.
LAT = 41.3874
LON = 2.1686

CACHE_SECONDS = 60 * 60  # the forecast doesn't change much within an hour
RETRY_SECONDS = 5 * 60   # after a failed request, wait this long before trying again
_cache = {}              # (lat, lon, past_days) -> (when it was fetched, data)


def sky_from_code(code):
    """Open-Meteo's weather code (WMO) -> "sunny", "partly", "cloudy", "rain", "snow" or "storm"."""
    if code is None:
        return None
    if code <= 1:
        return "sunny"
    if code == 2:
        return "partly"
    if code in (3, 45, 48):  # overcast or fog
        return "cloudy"
    if 71 <= code <= 77 or code in (85, 86):
        return "snow"
    if code >= 95:
        return "storm"
    return "rain"  # drizzle, rain and showers


def get_daily_weather(lat=LAT, lon=LON, past_days=14):
    """Returns {date: {"tmax", "humidity", "pressure", "daylight", "sky"}} from `past_days` ago
    until tomorrow (daylight in hours; sky as in sky_from_code), or None if Open-Meteo can't
    be reached."""
    key = (lat, lon, past_days)
    cached = _cache.get(key)
    if cached and time.monotonic() - cached[0] < CACHE_SECONDS:
        return cached[1]

    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&"
        "daily=temperature_2m_max,relative_humidity_2m_mean,surface_pressure_mean,daylight_duration,"
        "weather_code&"
        f"past_days={past_days}&forecast_days=2&"
        "timezone=Europe%2FMadrid"
    )
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            daily = json.load(response)["daily"]
    except (OSError, ValueError, KeyError) as error:
        print(f"[weather] Couldn't get the forecast from Open-Meteo: {error}")
        _cache[key] = (time.monotonic() - CACHE_SECONDS + RETRY_SECONDS, None)
        return None

    data = {}
    for i, day in enumerate(daily["time"]):
        tmax = daily["temperature_2m_max"][i]
        humidity = daily["relative_humidity_2m_mean"][i]
        pressure = daily["surface_pressure_mean"][i]
        daylight = daily["daylight_duration"][i]
        if None in (tmax, humidity, pressure, daylight):
            continue  # Open-Meteo sometimes has gaps; skip that day
        data[date.fromisoformat(day)] = {
            "tmax": tmax,
            "humidity": humidity,
            "pressure": pressure,
            "daylight": round(daylight / 3600, 2),  # the API gives seconds
            "sky": sky_from_code(daily.get("weather_code", [None] * len(daily["time"]))[i]),
        }
    _cache[key] = (time.monotonic(), data)
    return data


# ---- Live monitor (Requisit 2, by wen14c) ----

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

            # Hora actual arrodonida a l'hora en punt per buscar-la a l'historial
            hora_actual_prefix = actual["time"][:13] + ":00"
            hores = horari["time"]
            temps = horari["temperature_2m"]

            canvi_24h = None
            if hora_actual_prefix in hores:
                idx_ara = hores.index(hora_actual_prefix)
                if idx_ara >= 24:
                    temp_fa_24h = temps[idx_ara - 24]
                    canvi_24h = round(actual["temperature_2m"] - temp_fa_24h, 1)

            # Hores de llum d'avui (l'API les dona en segons)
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


@click.command("weather")
def weather_monitor_command():
    """Mostra el temps actual de Barcelona cada 15 segons (Ctrl+C per aturar)."""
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
