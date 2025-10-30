datas = open("Day 6.txt", "r")
datas = datas.read()
datas = datas.split("\n")

tf = []
for elt in datas :
    tf.append(list(elt))

def verif(t : list) :
    res = 0
    for elt in t :
        for elt2 in elt :
            if elt2 == "X" :
                res += 1
    return res

def moove(t : list) :
    tmp = t.copy()
    for i in range(len(tmp)) :
        elt = tmp[i]
        if "^" in elt :
            x = i
            y = tmp[i].index("^")
            if x == 0 :
                tmp[x][y] = "X"
                return tmp
            elif tmp[x-1][y] == "#" :
                tmp[x][y] = ">"
                return tmp
            else :
                tmp[x-1][y] = "^"
                tmp[x][y] = "X"
                return tmp
        if "v" in elt :
            x = i
            y = tmp[i].index("v")
            if x == len(tmp) - 1 :
                tmp[x][y] = "X"
                return tmp
            elif tmp[x+1][y] == "#" :
                tmp[x][y] = "<"
                return tmp
            else :
                tmp[x+1][y] = "v"
                tmp[x][y] = "X"
                return tmp
        if "<" in elt :
            x = i
            y = tmp[i].index("<")
            if y == 0 :
                tmp[x][y] = "X"
                return tmp
            elif tmp[x][y-1] == "#" :
                tmp[x][y] = "^"
                return tmp
            else :
                tmp[x][y-1] = "<"
                tmp[x][y] = "X"
                return tmp
        if ">" in elt :
            x = i
            y = tmp[i].index(">")
            if y == len(elt) - 1 :
                tmp[x][y] = "X"
                return tmp
            elif tmp[x][y+1] == "#" :
                tmp[x][y] = "v"
                return tmp
            else :
                tmp[x][y+1] = ">"
                tmp[x][y] = "X"
                return tmp

    return []

def day6_1(t : list) :
    t1 = t.copy()
    res = 0
    while len(t1) != 0 :
        res = verif(t1)
        t1 = moove(t1)
    return res

grid = [
    "....#.....",
    ".........#",
    "..........",
    "..#.......",
    ".......#..",
    "..........",
    ".#..^.....",
    "........#.",
    "#.........",
    "......#...",
]
grid2 = []
for elt in grid :
    grid2.append(list(elt))

print(day6_1(tf))