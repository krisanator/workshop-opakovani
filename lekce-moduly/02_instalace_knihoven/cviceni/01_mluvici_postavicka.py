# Cvičení 1 – Mluvící postavička
# Doplň kód pod zadání a soubor spusť (Run).

# Zeptej se uživatelky, co má postavička říct a která to má být
#    (třeba cow, tux nebo dragon). Pak ji nech promluvit.
#
#    cowsay.draw(text, cowsay.CHARS[jmeno]) nechá mluvit postavičku
#    podle jména. Seznam jmen je v cowsay.char_names. Když jméno
#    v seznamu není, vypiš, ze kterých jde vybírat.

import cowsay

def spatna_postavicka():
    global jmeno
    while jmeno not in cowsay.char_names:
        print("To nejde, vyber si jednu z těchto:", cowsay.char_names)
        jmeno = input("Která postavička?").strip().lower()
        if jmeno in cowsay.char_names:
            text = input("Co má postavička říct?")
            cowsay.draw(text, cowsay.CHARS[jmeno])
            break

print("Seznam postaviček:", cowsay.char_names)

jmeno = input("Která postavička?").strip().lower()
if jmeno in cowsay.char_names:
    text = input("Co má postavička říct?")
    cowsay.draw(text, cowsay.CHARS[jmeno])
else:
        spatna_postavicka()




