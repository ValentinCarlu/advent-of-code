d = open("day3.txt", "r").read().split("\n")
# d = ["987654321111111",
# "811111111111119",
# "234234234234278",
# "818181911112111"]

# d = ["89888891111"]

def rechercheMax(t : list, g,d) :
    maxi = 0
    imaxi = None
    for i in range(g, d) :
        if t[i] > maxi :
            maxi = t[i]
            imaxi = i
    return maxi, imaxi

res = 0

for elt in d :
    tmp = [int(e) for e in elt]
    tab = []
    last = 0
    for i in range(12) :
        v, iv = rechercheMax(tmp, last, len(tmp)-(11-i))
        last = iv + 1
        tab.append((v,iv))
    
    tab = sorted(tab, key=lambda x : x[1])
    final = 0
    for c, _ in tab :
        final = final*10+c
    
    print(tab)
    print(final)
    res += final   

print(res)
