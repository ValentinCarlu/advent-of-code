d = open("day3.txt", "r").read().split("\n")
# d = ["987654321111111",
# "811111111111119",
# "234234234234278",
# "818181911112111"]

# d = ["89888891111"]

res = 0

for elt in d :
    tmp = [int(e) for e in elt]
    ia = None
    ib = None

    a = 0
    b = 0
    for i in range(len(tmp)) :
        if tmp[i] > a :
            b = a
            ib = ia
            ia = i
            a = tmp[i]
            if i != len(tmp) - 1 :
                ib = None
                b = 0
        elif tmp[i] > b :
            ib = i
            b = tmp[i]

    if ia < ib :
        print(a*10+b)
        res += a*10+b
    elif ia > ib :
        print(b*10+a)
        res += b*10+a
    else :
        res = None

print(res)