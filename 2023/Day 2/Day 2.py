fichier_split  = []

datas = open("Day 2.txt","r")
datas = datas.read()
datas = datas.split("\n")
for x in datas : 
    fichier_split.append(x.split(";"))

def day_2(liste : list) :
    dico = {}
    res = 0
    for i in liste :
        id_game = 0 
        if i[0][6] == ":" :
            id_game = int(i[0][5])
        elif i[0][7] == ":" :
            id_game = int(i[0][5:7])
        else : 
            id_game = int(i[0][5:8])
        dico[id_game] = True
        for j in i :
            while dico[id_game] == True :
                vert = 0
                rouge = 0
                bleu = 0
                if j.find("green") == -1 :
                    pass
                else :
                    if j[j.find("green") - 3] == " " :
                        pass
                    else :
                        vert = int(j[j.find("green") - 3 : j.find("green") - 1])
                if vert > 13 :
                    dico[id_game] = False 
                else : 
                    if j.find("red") == -1 :
                        pass
                    else :
                        if j[j.find("red") - 3] == " " :
                            pass
                        else :
                            rouge = int(j[j.find("red") - 3 : j.find("red") - 1])
                    if rouge > 12 :
                        dico[id_game] = False 
                    else :
                        if j.find("blue") == -1 :
                            pass
                        else :
                            if j[j.find("blue") - 3] == " " :
                                pass
                            else :
                                bleu = int(j[j.find("blue") - 3 : j.find("blue") - 1])
                        if bleu > 14 :
                            dico[id_game] = False 
                break 
    for z in range(1,101) :
        if dico[z] == True :
            res += z
    return res
#print(day_2(fichier_split))

#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------
#---------------------------------------------------------------

import re

fichier_split2  = []

datas = open("Day 2.txt","r")
datas = datas.read()
datas = datas.split("\n")
for x in datas : 
    fichier_split2.append(re.split("; |, |: ",x))

def day_2_second_part(liste : list) :
    somme = 0
    for i in liste :
        max_vert = 0
        max_bleu = 0
        max_rouge = 0
        for j in i :
            if "green" in j :
                if int(j[0:2]) > max_vert :
                    max_vert = int(j[0:2])
            elif "blue" in j :
                if int(j[0:2]) > max_bleu :
                    max_bleu = int(j[0:2])
            elif "red" in j :
                if int(j[0:2]) > max_rouge :
                    max_rouge = int(j[0:2])
        somme += max_rouge*max_bleu*max_vert
    return somme 


print(day_2_second_part(fichier_split2))