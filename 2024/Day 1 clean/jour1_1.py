from typing import List, Tuple
from collections import deque

datas = open("Jour1.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def tri(tab : list) -> Tuple[List, List] :
    t1 = []
    t2 = []
    for chaine in tab :
        tmp = chaine.split("   ") 
        t1.append(int(tmp[0]))
        t2.append(int(tmp[1]))
    return sorted(t1), sorted(t2)

def calcul(t1 : list, t2 : list) -> int :
    somme = 0
    premier_tableau = deque(t1)
    second_tableau = deque(t2)
    
    while premier_tableau :
        somme += abs(premier_tableau.popleft() - second_tableau.popleft())
    
    return somme

t = tri(datas)
print(calcul(t[0], t[1]))