d = open("day1.txt", "r").read().split("\n")

# d= [
# "L68",
# "L30",
# "R48",
# "L5",
# "R60",
# "L55",
# "L1",
# "L99",
# "R14",
# "L82"]

res = 50
p = 0
for i in range(len(d)) :
    elt = d[i]
    direction = elt[0]
    v = int(elt[1:])
    if direction == 'L' :
        v = -v
    if v >= 0 :
        for _ in range(1, v+1) :
            res += 1
            res %=100
            if res == 0 :
                p += 1
    else :
        for _ in range(1, abs(v)+1) :
            res -= 1
            res %= 100
            if res == 0 :
                p += 1
    if i % 100 == 0 :
        print(i)
   

print(p)