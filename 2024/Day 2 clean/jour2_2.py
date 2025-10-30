from typing import List

datas = open("Jour2.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def expl(tab : list) -> List[List[int]] :
    res = []
    for chaine in tab :
        res.append([int(elt) for elt in chaine.split(" ")])
    return res

def test(tab : list, joker = True) -> bool :
    signe = None
    # Les tableaux du fichier contiennent au moins 2 valeurs
    print(tab, joker)
    c = tab[1] - tab[0]
    if c < 0 :
        signe = -1
    elif c > 0 :
        signe = 1
    else :
        if joker :
            if test(tab[1:], False) or test(tab[0:1] + tab[2:], False) :
                print("T1")
                return True
            else :
                print("F1")
                return False
        else :
            print("F2")
            return False
    valeur = (1*signe, 2*signe, 3*signe)
    i = 1
    while i < len(tab):
        c = tab[i] - tab[i-1]
        print(tab, c)
        if c not in valeur :
            if joker :
                if test(tab[:i-1] + tab[i:], False) or test(tab[:i] + tab[i+1:], False) :
                    print("T2")
                    return True
                else :
                    return False
            else :
                print("F3")
                return False
        i += 1
    print("T3")
    return True

def calcul(tab : list) -> int :
    somme = 0
    for t in tab :
        if test(t) :
            somme += 1
    return somme
            

print(calcul(expl(datas)))
# tt = [39, 36, 35, 35, 32, 30, 26]
# print(test(tt))

# regler probleme signe