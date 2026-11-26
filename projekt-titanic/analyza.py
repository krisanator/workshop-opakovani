# Titanic – ANALÝZA
#
# Sem piš funkce, které něco spočítají a výsledek vrátí (return).
# Nepatří sem žádný input() ani print(), ty piš do zprava.py.
# Díky tomu půjdou funkce z tohohle souboru testovat.
#
# Začni krokem 1: cviceni/01_nacteni.md

import csv
from pathlib import Path

# Složka, ve které leží tenhle soubor, a cesta k datům v ní.
# Díky tomu program data najde, ať ho spouštíš odkudkoliv.
SLOZKA = Path(__file__).parent
SOUBOR = SLOZKA / "Titanic-Dataset.csv"


def nacti_pasazery(SOUBOR):
    with open(SOUBOR, encoding="utf-8") as f:
        radky = list(csv.DictReader(f))
    return radky


def cislo_nebo_nic(text):
    if len(text) == 0:
        return None
    elif text.isdigit():
        return float(text)
    else:
        return text

def uprav_pasazera(radek):
    novy_radek = radek.copy()
    novy_radek["Survived"] = int(novy_radek["Survived"])
    novy_radek["Pclass"] = int(novy_radek["Pclass"])
    novy_radek["SibSp"] = int(novy_radek["SibSp"])
    novy_radek["Parch"] = int(novy_radek["Parch"])
    novy_radek["Fare"] = float(novy_radek["Fare"])
    novy_radek["Age"] = cislo_nebo_nic(novy_radek["Age"])
    return novy_radek


def prumerny_vek(pasazeri):
    prumer_vek_pasazeru = 0
    for pasazer in pasazeri:
        prumer_vek_pasazeru = prumer_vek_pasazeru + pasazer["Age"]
        return prumer_vek_pasazeru

