datas = open("Day 1.txt", "r")
datas = datas.read()
datas = datas.split("\n")
dico_rep = {
        "1" : 1,
        "2" : 2,
        "3" : 3,
        "4" : 4,
        "5" : 5,
        "6" : 6,
        "7" : 7, 
        "8" : 8,
        "9" : 9,
        "one" : 1,
        "two" : 2,
        "three" : 3,
        "four" : 4,
        "five" : 5,
        "six" : 6,
        "seven" : 7,
        "eight" : 8,
        "nine" : 9}

def day_1(liste : list) :
    stockage = 0
    for i in liste :
        tab = []
        minimum = 10000000
        maximum = 0
        mini_valeur = ""
        max_valeur = ""
        for j in dico_rep.keys() :
            if j in i :
                chiffre = i.count(j)
                for _ in range(0,chiffre) :
                    tab.append(j)
        i2 = i
        for elt in tab : 
            if i2.index(elt) < minimum :
                minimum = i2.index(elt)
                mini_valeur = elt
            if i2.index(elt) > maximum :
                maximum = i2.index(elt) 
                max_valeur = elt
            if len(elt) == 1 :
                i2 = i2[0:i2.index(elt)] + "*"*1 + i2[i2.index(elt)+1:len(i2)]
            if len(elt) > 1 :
                i2 = i2[0:i2.index(elt)+1] + "*"*(len(elt)-2) + i2[i2.index(elt)+len(elt)-1:len(i2)]
        if mini_valeur == "" and max_valeur != "":
            mini_valeur = max_valeur
        elif mini_valeur != "" and max_valeur == "":
            max_valeur = mini_valeur
        stockage = stockage + dico_rep[mini_valeur] * 10 + dico_rep[max_valeur]
    return stockage

print(day_1(datas))

