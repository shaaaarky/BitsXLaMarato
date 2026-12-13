<div align="center">

# 🌅 Demà, millor

**Una web per a persones amb esclerosi múltiple que ajuda a anticipar els dies difícils.**

La nostra proposta per al repte *«Demà millor»* de la hackathon **#BitsXLaMarató**

Català · Castellano · English

<br>

<img src="docs/captures/portada.jpg" alt="Portada de Demà, millor" width="760">

</div>

---

## ✨ Què fa

| | |
|---|---|
| 📝 **Registre diari** | Sis preguntes, una per una, amb un control lliscant de l'1 al 100. Menys d'un minut i sense saturar. |
| 🌤️ **Estat de demà** | Preveu com et trobaràs demà a partir dels teus últims 5 dies i del temps, i t'explica **per què**. |
| 📈 **El teu historial** | Gràfic de com t'has trobat des que vas crear el perfil, al costat del que preveia el model. |
| 💶 **Cost ocult** | Calcula quant pagues de la teva butxaca mentre esperes que et resolguin l'ajut públic. |
| ♿ **Accessible** | Mode de text gran amb el botó **Aa**, es pot fer servir només amb el teclat i funciona al mòbil. |

<table>
  <tr>
    <td width="50%"><img src="docs/captures/registre.jpg" alt="Registre pas a pas amb control lliscant"></td>
    <td width="50%"><img src="docs/captures/inici.jpg" alt="Estat de demà i historial"></td>
  </tr>
  <tr>
    <td align="center"><sub>El registre: una pregunta cada vegada</sub></td>
    <td align="center"><sub>L'estat de demà i l'historial</sub></td>
  </tr>
</table>

---

## 🚀 Posa-la en marxa

Necessites **Python 3.10 o més nou**.

```bash
python -m venv .venv
source .venv/bin/activate        # a Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run --debug
```

Obre **http://127.0.0.1:5000**, crea un compte i ja està. La base de dades (`app/data/main.db`) es crea sola.

### Prova-la amb dades d'exemple

Per veure-la plena sense esperar cinc dies, crea un compte, omple el perfil i executa:

```bash
flask --app app demo-data el-teu-correu@exemple.cat
```

Hi afegeix unes cinc setmanes de registres **inventats** i hi passa el model de previsió real amb el temps real d'aquells dies.

### Altres ordres

| Ordre | Què fa |
|---|---|
| `flask --app app weather` | Monitor del temps a Barcelona en directe, cada 15 segons. `Ctrl+C` per aturar-lo. |
| `flask --app app --help` | Llista totes les ordres. |

---

## 🧠 Com funciona la previsió

```mermaid
flowchart LR
    R["📝 Registre diari<br/>últims 5 dies"] --> M["🧮 Model de previsió<br/>risk.py"]
    W["🌤️ Open-Meteo<br/>temps d'aquests dies i de demà"] --> M
    M --> S["Risc de 0 a 100<br/>i els motius"]
    S --> E["Estat de demà<br/>100 − risc"]
    S --> H["Historial"]
```

1. Cada dia respons com et trobes i cinc preguntes més: **fatiga, son, estrès, activitat física** i **quant t'han afectat els símptomes**.
2. Quan deses, `forecast.py` agafa els últims 5 dies (n'has de tenir 5 dels últims 14) i hi afegeix el temps d'Open-Meteo: temperatura màxima, humitat, pressió i hores de llum.
3. El model de `risk.py` dona un **risc de 0 a 100** i els factors que més hi pesen, que la web tradueix i ensenya a «Per què?».
4. Per comparar-ho amb com et trobes, el risc es gira: `previsió = 100 − risc`.

> [!NOTE]
> De moment la ubicació és sempre Barcelona (`weather.py`). Es pot actualitzar canviant les coordenades de posició dins de (`weather.py`). 

> [!IMPORTANT]
> Les previsions són orientatives i **no substitueixen el consell del teu equip mèdic**.

---

## 🗂️ Estructura del projecte

```text
.
├── app/
│   ├── __init__.py         crea l'app Flask i registra les ordres
│   ├── routes.py           totes les pàgines (URL → plantilla)
│   ├── db.py               SQLite: connexió, taules i actualitzacions de l'esquema
│   │
│   ├── handle_login.py     comptes i contrasenyes
│   ├── handle_profile.py   dades personals i la seva validació (DNI, telèfon…)
│   ├── handle_status.py    registre diari, previsions i historial
│   ├── handle_costs.py     calculadora del cost ocult
│   │
│   ├── risk.py             model de previsió (Jordi)
│   ├── forecast.py         connecta el registre i el temps amb el model
│   ├── weather.py          temps d'Open-Meteo i el monitor (wen14c)
│   ├── charts.py           dades del gràfic de l'historial
│   ├── translations.py     tots els textos, en ca / es / en
│   ├── demo_data.py        l'ordre demo-data
│   │
│   ├── templates/          pàgines HTML (Jinja)
│   ├── static/             CSS, JavaScript i banderes
│   └── data/main.db        la base de dades (no es puja a git)
│
├── docs/captures/          les imatges d'aquest README
├── requirements.txt
└── .github/CODEOWNERS
```

Els fitxers `handle_*.py` llegeixen i escriuen a la base de dades. `risk.py`, `weather.py` i `charts.py` no hi toquen.

---

## 🌍 Afegir o canviar un text

Tots els textos són a [`app/translations.py`](app/translations.py), cadascun amb les tres llengües:

```python
"next": {"ca": "Següent", "es": "Siguiente", "en": "Next"},
```

I es fan servir així:

```jinja
<button>{{ t("next") }}</button>
```

A Python, `t("next")`. Si un text porta valors, van entre claus: `t("hello", name="Anna")` → «Hola, Anna!».

---

## 🛠️ Tecnologia

- **Flask** amb plantilles Jinja, i **SQLite** com a base de dades
- **HTML, CSS i JavaScript** sense cap framework ni pas de compilació
- El gràfic es dibuixa al servidor en **SVG**
- **Open-Meteo** per al temps (gratuït, sense clau)
- Font **Plus Jakarta Sans**

---

## 🤝 Com treballem amb git

`main` està protegida: cada canvi va en una branca pròpia i entra amb una **pull request**, que ha d'aprovar el responsable de l'equip.

```bash
git switch -c nom-de-la-feina
# … canvis i commits …
git push -u origin nom-de-la-feina
```

Després obre la PR a GitHub, amb `main` com a base.

---

<div align="center">
<sub>Fet amb 💚 a la hackathon #BitsXLaMarató</sub>
</div>
