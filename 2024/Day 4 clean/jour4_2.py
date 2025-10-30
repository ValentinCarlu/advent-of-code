datas = open("Jour4.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def jour4_2(t : list) :
    x, y = len(t), len(t[0])
    somme = 0
    motif = [
        ("M", "S"),
        ("S", "M")
    ]
    for i in range(1,x-1) :
        for j in range(1,y-1) :
            if t[i][j] == "A" :
                diag1 = t[i+1][j+1], t[i-1][j-1]
                diag2 = t[i-1][j+1], t[i+1][j-1]
                if diag1 in motif and diag2 in motif :
                    somme += 1
    return somme

print(jour4_2(datas))