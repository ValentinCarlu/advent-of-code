from typing import List, Tuple, Dict
from collections import deque

datas = open("Jour1.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def tri(tab : list) -> Tuple[List, Dict] :
    t = []
    d = {}
    for chaine in tab :
        tmp = chaine.split("   ") 
        t.append(int(tmp[0]))

        nb2 = int(tmp[1])
        if nb2 in d.keys() :
            d[nb2] += 1
        else :
            d[nb2] = 1
    return sorted(t), d

def calcul(t : list, d : list) -> int :
    somme = 0
    tableau = deque(t)
    
    while tableau :
        valeur = tableau.popleft()
        if valeur in d.keys() :
            somme += valeur * d[valeur]
    
    return somme

t = tri(datas)
print(calcul(t[0], t[1]))