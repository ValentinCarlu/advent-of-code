datas = open("Jour4.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def jour4_1(t : list) -> int :
    x, y = len(t), len(t[0])
    chaines = ("XMAS", "SAMX")
    somme = 0
    for i in range(x) :
        for j in range(y) :
            if j <= y-4 and t[i][j:j+4] in chaines :
                somme += 1
            if i <= x-4 and t[i][j] + t[i+1][j] + t[i+2][j] + t[i+3][j] in chaines :
                somme += 1 
            if j <= y-4 and i <= x-4 and t[i][j] + t[i+1][j+1] + t[i+2][j+2] + t[i+3][j+3] in chaines :
                somme += 1
            if j <= y-4 and i >= 3 and t[i][j] + t[i-1][j+1] + t[i-2][j+2] + t[i-3][j+3] in chaines :
                somme += 1
    return somme

print(jour4_1(datas))