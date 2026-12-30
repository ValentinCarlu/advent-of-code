datas = open("day3.txt","r")
datas = datas.read()
datas = datas.split("\n")

# datas = """467..114..
# ...*......
# ..35..633.
# ......#...
# 617*......
# .....+.58.
# ..592.....
# ......755.
# ...$.*....
# .664.598..""".split("\n")

# pas optimisé mais beaucoup plus simple :)
def recherche(i) :
    global datas
    liste = []
    current = None 
    start = None
    for j in range(len(datas[i])) :
        e = datas[i][j]
        if e in "1234567890" :
            if current == None :
                start = j
                current = e
            else :
                current += e
        elif current != None :
            liste.append((int(current), start, j-1))
            current = None
            start = None
    if current != None :
        liste.append((int(current), start, j-1))
    return liste

def liste_num(i,j) :
    global datas
    liste = []
    if j > 0 and datas[i][j-1] in "1234567890" :
        tmp = ""
        k = j-1
        while k >= 0 and datas[i][k] in "1234567890" :
            tmp = datas[i][k] + tmp
            k-=1
        liste.append(int(tmp))
    if j < len(datas[i])-1 and datas[i][j+1] in "1234567890":
        tmp = ""
        k = j+1
        while k <= len(datas[i])-1 and datas[i][k] in "1234567890" :
            tmp += datas[i][k]
            k+=1
        liste.append(int(tmp))

    if i > 0 :
        top = recherche(i-1)

        check = [j]
        if j > 0 : check.append(j-1)
        if j < len(datas[i]) : check.append(j+1)
        for nb, x, y in top :
            if x > max(check) :
                break
            for e in check :
                if e >= x and e <= y :
                    liste.append(nb)
                    break
    
    if i < len(datas)-1 :
        bottom = recherche(i+1)
        
        check = [j]
        if j > 0 : check.append(j-1)
        if j < len(datas[i]) : check.append(j+1)
        # print(bottom, j, check)
        for nb, x, y in bottom :
            if x > max(check) :
                break
            for e in check :
                if e >= x and e <= y :
                    liste.append(nb)
                    break

    return liste
    

somme = 0
for i in range(len(datas)) :
    for j in range(len(datas[i])) :
        if datas[i][j] == "*" :
            liste = liste_num(i,j)
            if len(liste) == 2 :
                somme += liste[0]*liste[1]

print(somme)