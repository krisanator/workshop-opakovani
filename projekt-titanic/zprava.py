# Titanic – ZPRÁVA
#
# Tenhle soubor spouštíš (Run). Volá funkce z analyza.py a vypisuje
# výsledky. Patří sem všechno s print() a input().
#
# Začni krokem 1: cviceni/01_nacteni.md
from itertools import count

import analyza

print("Titanic")
print(f"Data jsou v souboru {analyza.SOUBOR.name}.")

pasazeri = analyza.nacti_pasazery(analyza.SOUBOR)

print("Pasažérů celkem:", len(pasazeri))
print("Sloupce:", list(pasazeri[0].keys()))
print(pasazeri[0]["Name"])

for pasazer in pasazeri:
    vek_pasazera = pasazer["Age"]
    analyza.cislo_nebo_nic(vek_pasazera)

pasazeri_none = 0
novi_pasazeri = []

for pasazer in pasazeri:
    upr_pasazer = analyza.uprav_pasazera(pasazer)
    novi_pasazeri.append(upr_pasazer)
    if upr_pasazer["Age"] is None:
        pasazeri_none = pasazeri_none + 1

print(f"{pasazeri_none} pasažérů nemá vyplněný věk.")

print(analyza.prumerny_vek(novi_pasazeri))
