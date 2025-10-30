datas = open("Day 3.txt","r")
datas = datas.read()
datas = datas.split("\n")

tab = ["*", "#", "$", "/", "@", "+", "&", "%", "-", "="] 
def day_3(liste : list) :
    somme_finale = 0
    tab_index = []
    new_tab = []
    new_new_tab = []
    tab_utile = []
    verif_final = []
    test = []
    for i in liste :
        tab_temp = []
        for j in i :
            if j in tab :
                tab_temp.append(i.index(j))
                i = i[0 : i.index(j)] + "." + i[i.index(j) + 1: len(i)]
        new_tab.append(i)
        tab_index.append(tab_temp)
    for i2 in new_tab :
        new_new_tab.append(i2.split("."))
    for i3 in new_new_tab :
        tab_temp = []
        for j3 in i3 :
            if j3 != "" :
                tab_temp.append(j3)
        tab_utile.append(tab_temp)
    for i4 in range(0, len(new_tab)) :
        verif = []
        for nombre in tab_utile[i4] :
            if len(nombre) == 3 :
                verif.append([int(nombre), True, [new_tab[i4].find(nombre),new_tab[i4].find(nombre)+1,new_tab[i4].find(nombre)+2]])
            elif len(nombre) == 2 :
                verif.append([int(nombre), True, [new_tab[i4].find(nombre),new_tab[i4].find(nombre)+1]])
            elif len(nombre) == 1 :
                verif.append([int(nombre), True, [new_tab[i4].find(nombre)]])
        verif_final.append(verif)

    for i5 in range(0, len(tab_index)) :
        for j5 in verif_final[i5] :
            penalty = 0
            for k5 in j5[2] :
                if k5 != 0 and k5 != len(tab_index) - 1 : 
                    if i5 != 0 and i5 != len(tab_index)-1 :
                        if k5 in tab_index[i5] or k5-1 in tab_index[i5] or k5+1 in tab_index[i5] or k5 in tab_index[i5-1] or k5-1 in tab_index[i5-1] or k5+1 in tab_index[i5-1] or k5 in tab_index[i5+1] or k5-1 in tab_index[i5+1] or k5+1 in tab_index[i5+1]:
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                    elif i5 == 0  :
                        if k5 in tab_index[i5+1] or k5-1 in tab_index[i5+1] or k5+1 in tab_index[i5+1] or k5 in tab_index[i5] or k5-1 in tab_index[i5] or k5+1 in tab_index[i5]:
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                    elif i5 == len(tab_index)-1 :
                        if k5 in tab_index[i5] or k5-1 in tab_index[i5] or k5+1 in tab_index[i5] or k5 in tab_index[i5-1] or k5-1 in tab_index[i5-1] or k5+1 in tab_index[i5-1] :
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                elif k5 == 0 :
                    if i5 != 0 and i5 != len(tab_index)-1 :
                        if k5 in tab_index[i5] or k5+1 in tab_index[i5] or k5 in tab_index[i5-1] or k5+1 in tab_index[i5-1] or k5 in tab_index[i5+1] or k5+1 in tab_index[i5+1]:
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                    elif i5 == 0  :
                        if k5 in tab_index[i5+1] or k5+1 in tab_index[i5+1] or k5 in tab_index[i5] or k5+1 in tab_index[i5]:
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                    elif i5 == len(tab_index)-1 :
                        if k5 in tab_index[i5] or k5+1 in tab_index[i5] or k5 in tab_index[i5-1] or k5+1 in tab_index[i5-1] :
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                elif k5 == len(tab_index) - 1 : 
                    if i5 != 0 and i5 != len(tab_index)-1 :
                        if k5 in tab_index[i5] or k5-1 in tab_index[i5] or k5 in tab_index[i5-1] or k5-1 in tab_index[i5-1] or k5 in tab_index[i5+1] or k5-1 in tab_index[i5+1] :
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                    elif i5 == 0  :
                        if k5 in tab_index[i5+1] or k5-1 in tab_index[i5+1] or k5 in tab_index[i5] or k5-1 in tab_index[i5] :
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
                    elif i5 == len(tab_index)-1 :
                        if k5 in tab_index[i5] or k5-1 in tab_index[i5] or k5 in tab_index[i5-1] or k5-1 in tab_index[i5-1] :
                            pass
                        else : 
                            penalty += 1
                            if penalty == len(j5[2]) :
                                j5[1] = False
            if j5[1] == True :
                somme_finale += j5[0]

    return somme_finale


print(day_3(datas))

