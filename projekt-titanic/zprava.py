# Titanic – ZPRÁVA
#
# Tenhle soubor spouštíš (Run). Volá funkce z analyza.py a vypisuje
# výsledky. Patří sem všechno s print() a input().
#
# Začni krokem 1: cviceni/01_nacteni.md

import analyza

print("Titanic")
print(f"Data jsou v souboru {analyza.SOUBOR.name}.")

pasazeri = analyza.nacti_pasazery(analyza.SOUBOR)

print("Pasažéru celkem:", len(pasazeri))
print("Sloupce:",list(pasazeri[0].keys()))
print(pasazeri[0]["Name"])

