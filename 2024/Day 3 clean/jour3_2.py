from typing import List
import re

datas = open("Jour3.txt", "r")
datas = datas.read()
datas = datas.split("\n")
datas = ''.join(datas)

def def_zone(texte : str) -> str :
    res = ""
    tab = []
    for elt in re.finditer(r"do\(\)", texte) :
        tab.append((elt.start(), True))
    
    for elt in re.finditer(r"don't\(\)", texte) :
        tab.append((elt.start(), False))

    tab = sorted(tab, key = lambda x : x[0])

    actuel = False
    debut = None

    res += texte[:tab[0][0]]

    for chiffre, booleen in tab :
        if actuel != booleen :
            actuel = booleen
            if booleen :
                debut = chiffre
            else :
                res += texte[debut:chiffre]

    if actuel :
        res += texte[debut:]
    return res

def calcul(texte : str) -> int :
    somme = 0
    tab = re.findall(r"mul\(\d{1,3},\d{1,3}\)", texte)
    for elt in tab :
        tmp = re.findall(r"\d{1,3}", elt)
        somme += int(tmp[0]) * int(tmp[1])
    return somme

print(calcul(def_zone(datas)))