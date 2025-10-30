from typing import List
import re

datas = open("Jour3.txt", "r")
datas = datas.read()
datas = datas.split("\n")
datas = ''.join(datas)

def calcul(texte : str) -> int :
    somme = 0
    tab = re.findall(r"mul\(\d{1,3},\d{1,3}\)", texte)
    for elt in tab :
        tmp = re.findall(r"\d{1,3}", elt)
        somme += int(tmp[0]) * int(tmp[1])
    return somme

print(calcul(datas))