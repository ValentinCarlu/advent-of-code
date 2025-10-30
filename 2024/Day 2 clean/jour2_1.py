from typing import List

datas = open("Jour2.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def expl(tab : list) -> List[List[int]] :
    res = []
    for chaine in tab :
        res.append([int(elt) for elt in chaine.split(" ")])
    return res

def test(tab : list) -> bool :
    signe = None
    # Les tableaux du fichier contiennent au moins 2 valeurs
    c = tab[1] - tab[0]

    if c < 0 :
        signe = -1
    elif c > 0 :
        signe = 1
    else :
        return False
    valeur = (1*signe, 2*signe, 3*signe)
    for i in range(1, len(tab)) :
        c = tab[i] - tab[i-1]
        if c not in valeur :
            return False
    return True

def calcul(tab : list) -> int :
    somme = 0
    for t in tab :
        if test(t) :
            somme += 1
    return somme
            

print(calcul(expl(datas)))