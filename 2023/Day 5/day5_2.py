datas = open("day5.txt", "r")
datas = datas.read()
datas = datas.split("\n")

# datas = """seeds: 79 14 55 13

# seed-to-soil map:
# 50 98 2
# 52 50 48

# soil-to-fertilizer map:
# 0 15 37
# 37 52 2
# 39 0 15

# fertilizer-to-water map:
# 49 53 8
# 0 11 42
# 42 0 7
# 57 7 4

# water-to-light map:
# 88 18 7
# 18 25 70

# light-to-temperature map:
# 45 77 23
# 81 45 19
# 68 64 13

# temperature-to-humidity map:
# 0 69 1
# 1 0 69

# humidity-to-location map:
# 60 56 37
# 56 93 4""".split("\n")

tmp = list(map(int,datas[0][7:].split(" ")))

graines = []

for i in range(0,len(tmp),2) :
    graines.append((tmp[i], tmp[i]+tmp[i+1]-1))

res = []

interv = []
i = 2

while i < len(datas) :
    if datas[i][0].isalpha() :
        i += 1
        tmp = []
        while i < len(datas) and datas[i] != "" :
            a,b,c = map(int,datas[i].split())
            tmp.append((b,b+c-1,a-b))
            i += 1
        interv.append(tmp)
    i += 1

for tab in interv :
    # print(sum(b-a+1 for a,b in graines))
    res = []
    for a,b,c in tab :
        a_ajouter = []
        a_supprimer = []
        for x,y in graines :
            if x >= a and x <= b :
                a_supprimer.append((x,y))
                if y <= b :
                    res.append((x+c,y+c))
                else :
                    res.append((x+c,b+c))
                    a_ajouter.append((b+1,y))
            elif y >= a and y <= b :
                a_supprimer.append((x,y))
                res.append((a+c,y+c))
                a_ajouter.append((x,a-1))
            elif x < a and y > b :
                a_supprimer.append((x,y))
                res.append((a+c,b+c))
                a_ajouter.append((x,a-1))
                a_ajouter.append((b+1,y))
        for elt in a_supprimer :
            graines.remove(elt)
        for elt in a_ajouter :
            graines.append(elt)
    res += graines
    graines = res

print(min(a for a,b in graines))