Aquesta és la nostra implementació del repte "Demà millor" per la hackathon #BitsXLaMarató

ESTRUCTURA DEL PROJECTE (IDEA)
/
├── requirements.txt
├── app/
│   ├── __init__.py            # crea l'app Flask
│   ├── routes.py              # GET mostra el formulari, POST mostra el resultat
│   ├── risk.py                # predict_risk(), amb el C++ si hi és i Python si no
│   ├── costs.py               # compute_cost()
│   ├── weather.py             # Open-Meteo (temps i geocodificació)
│   ├── charts.py              # genera els gràfics en SVG al servidor
│   ├── db.py                  # SQLite
│   ├── templates/
│   │   ├── base.html          # estructura comuna i navegació
│   │   ├── index.html
│   │   ├── checkin.html
│   │   ├── prediction.html
│   │   ├── calculator.html
│   │   ├── calculator_result.html
│   │   ├── history.html
│   │   └── settings.html      # mida del text, contrast, ciutat
│   └── static/css/
│       ├── base.css
│       ├── layout.css
│       └── components.css
├── data/
│   ├── costs.json
│   ├── aid.json
│   └── seed.json
├── tests/
└── core/


