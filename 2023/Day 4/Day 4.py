from cgitb import reset


datas = open("Day 4.txt", "r")
datas = datas.read()
datas = datas.split("\n")
tab = []

#datas = ["Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53" ,
#"Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19" ,
#"Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1",
#"Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83",
#"Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36",
#"Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11"]
for i in datas :
    tab.append(i.split("|"))

winning_numbers = []

for i in tab :
    tab_temp = i[0][i[0].index(":") + 2 : len(i[0]) - 1]
    winning_numbers.append(tab_temp.split(" "))

winning_numbers_final = []
for i in winning_numbers :
    tab_temp = []
    for j in i :
        if len(j) != 0 :
            tab_temp.append(j)
    winning_numbers_final.append(tab_temp)

numbers = []

for i in tab :
    numbers.append(i[1].split(" "))

numbers_final = []

for i in numbers :
    tab_temp = []
    for j in i :
        if len(j) != 0 :
            tab_temp.append(j)
    numbers_final.append(tab_temp)

dico = {}
for i in range(0, len(numbers_final)) :
    dico[i] = 0

somme = 0

for y in range(0,len(numbers_final)) :
    tab_temp = []
    for y2 in numbers_final[y] :
        if y2 in winning_numbers_final[y] :
            tab_temp.append(y2)
        dico[y] = len(tab_temp)

dico_base = {} 
for i in range(0,len(numbers_final)) :
    dico_base[i] = 1

indeix = 0
for i in dico.values() :
    for j in range(i) : 
        for k in range(dico_base[indeix]) : 
            if indeix+1+j <= len(dico_base)-1 :
                dico_base[indeix+1+j] += 1
    indeix += 1

somme = 0
for i in dico_base.values() :
    somme += i 
print(somme)









"""for i in range(0, len(numbers_final)) :
    for j in range(0,dico[i]) :
        print(i)
        tab_temp = []
        for y in numbers_final[i] :
            if y in winning_numbers_final[i] :
                tab_temp.append(y)
        for chiffre in range(len(tab_temp)) :
            dico[i+chiffre+1] = dico[i+chiffre+1] + 1"""



"""def day_4(i, occurence, numbers_final, winning_numbers_final) :
     if i == len(numbers_final) :
         return res
    else :
        for j in range(occurence) :
            return day_4(i+1, occurence-1, numbers_final,winning_numbers_final)"""

