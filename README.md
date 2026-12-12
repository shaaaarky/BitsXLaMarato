Aquesta és la nostra implementació del repte "Demà millor" per la hackathon #BitsXLaMarató

# Demà, millor

Una web per a persones amb esclerosi múltiple:

- **Registre diari:** sis preguntes ràpides sobre com t'has trobat.
- **Estat de demà:** una previsió de com et trobaràs, a partir dels teus últims 5 registres i del temps, amb els motius.
- **Històric:** gràfic de com t'has trobat comparat amb el que preveia el model.
- **Cost ocult:** quant pagues mentre esperes que et resolguin l'ajut públic.

Està en català, castellà i anglès.

## Com engegar-la

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug
```

Obre http://127.0.0.1:5000. La base de dades (`app/data/main.db`) es crea sola la primera vegada.

## Ordres útils

| Ordre | Què fa |
|---|---|
| `flask --app app demo-data correu@exemple.cat` | Omple aquest compte amb 5 setmanes de registres **inventats** i hi passa el model de previsió amb el temps real. Va bé per a la demo. |
| `flask --app app weather` | Monitor del temps en directe a Barcelona (Requisit 2). Ctrl+C per aturar-lo. |

## Estructura

```
├── app/
│   ├── __init__.py         crea l'app Flask i registra les ordres
│   ├── routes.py           totes les pàgines (URL → plantilla)
│   ├── db.py               SQLite: la connexió i totes les taules
│   ├── handle_login.py     comptes i contrasenyes
│   ├── handle_profile.py   dades personals i la seva validació (DNI, telèfon…)
│   ├── handle_status.py    registre diari, previsions i històric
│   ├── handle_costs.py     calculadora del cost ocult
│   ├── risk.py             model de previsió (Jordi)
│   ├── forecast.py         connecta el registre i el temps amb el model
│   ├── weather.py          temps d'Open-Meteo i el monitor (wen14c)
│   ├── charts.py           dades del gràfic de l'històric
│   ├── translations.py     tots els textos, en ca / es / en
│   ├── demo_data.py        l'ordre demo-data
│   ├── templates/          pàgines HTML (Jinja)
│   ├── static/             CSS, JavaScript i banderes
│   └── data/main.db        la base de dades (no es puja a git)
├── requirements.txt
└── .github/CODEOWNERS      les PR a main les ha d'aprovar el líder
```

Els fitxers `handle_*.py` llegeixen i escriuen a la base de dades. `risk.py`, `weather.py` i `charts.py` no hi toquen.

## Com funciona la previsió

1. Cada dia l'usuari respon el registre, una pregunta cada vegada amb un control lliscant de l'1 al 100: com es troba, i fatiga, son, estrès, activitat i impacte dels símptomes. Aquestes cinc últimes es passen a l'escala d'1 a 5 del model.
2. Quan desa el registre, `forecast.py` agafa els últims 5 dies, hi afegeix el temps d'aquells dies i la previsió de demà (temperatura màxima, humitat, pressió i hores de llum, d'Open-Meteo) i crida `prediu_dema()` de `risk.py`.
3. El model dona un risc de 0 a 100 i els motius. Per comparar-lo amb com es troba l'usuari, es gira: `100 - risc`.

Calen 5 dies de registre (dels últims 14) per fer la primera previsió. De moment la ubicació és sempre Barcelona (`weather.py`).

## Afegir o canviar un text

Tots els textos són a `app/translations.py`. Afegeix-hi una clau amb les tres llengües i fes-la servir amb `{{ t("clau") }}` a les plantilles o amb `t("clau")` a Python.

## Com treballem amb git

`main` està protegida: cada canvi va en una branca i entra amb una pull request.

```bash
git switch -c nom-de-la-feina
git push -u origin nom-de-la-feina
```

Després obre la PR a GitHub (base `main`).
