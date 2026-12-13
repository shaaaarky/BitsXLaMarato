# Demà, millor

Web per a persones amb esclerosi múltiple: registre diari de com et trobes, previsió de com et
trobaràs demà, calculadora del cost ocult i registre de visites mèdiques. Projecte de la
hackathon #BitsXLaMarató.

## Instal·lació

Cal Python 3.10 o més nou.

```bash
git clone https://github.com/shaaaarky/BitsXLaMarato.git
cd BitsXLaMarato
python -m venv .venv
source .venv/bin/activate        # a Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Posar-la en marxa

```bash
flask --app app run --debug
```

Obre http://127.0.0.1:5000. La base de dades (`app/data/main.db`) es crea sola la primera
vegada i s'actualitza sola quan canvia l'esquema.

| Ordre | Què fa |
|---|---|
| `flask --app app demo-data <correu>` | Omple un compte amb unes cinc setmanes de registres d'exemple i les seves previsions |
| `flask --app app weather` | Monitor del temps en directe (`Ctrl+C` per aturar-lo) |
| `flask --app app --help` | Llista totes les ordres |

El temps és el de Barcelona. Per canviar la ubicació, canvia les coordenades `LAT` i `LON` de
`app/weather.py`.

## Estructura del projecte

```text
.
├── requirements.txt
├── docs/captures/          captures de pantalla
└── app/
    ├── __init__.py         crea l'app Flask i registra les ordres
    ├── routes.py           totes les pàgines (URL -> plantilla)
    ├── db.py               SQLite: taules i actualitzacions de l'esquema
    ├── translations.py     tots els textos, en català, castellà i anglès
    │
    ├── handle_login.py     comptes, contrasenyes i configuració (avisos, desactivar, esborrar)
    ├── handle_profile.py   dades personals i la seva validació
    ├── handle_status.py    registre diari, previsions, historial i ratxa de dies seguits
    ├── handle_costs.py     calculadora del cost ocult
    ├── handle_visits.py    visites mèdiques i el seu calendari
    │
    ├── risk.py             model de previsió (Jordi)
    ├── forecast.py         connecta el registre i el temps amb el model
    ├── weather.py          temps d'Open-Meteo i el monitor (wen14c)
    ├── charts.py           dades del gràfic de l'historial
    ├── demo_data.py        l'ordre demo-data
    │
    ├── data/               main.db (es crea sola, no és a git)
    ├── templates/          pàgines HTML (Jinja); les que comencen amb _ són peces compartides
    └── static/
        ├── css/            base.css (colors i mode fosc), layout.css, components.css
        ├── js/             un fitxer per funció: menú, gràfic, plegar seccions, registre,
        │                   alta en tres passos, configuració i pantalla de càrrega
        └── img/flags/      banderes dels idiomes
```
