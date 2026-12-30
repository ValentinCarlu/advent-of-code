d = open("day1.txt", "r").read().split("\n")

res = 50
p = 0
for elt in d :
    direction = elt[0]
    v = int(elt[1:])
    if direction == 'L' :
        res -= v
    else :
        res += v
    
    res %= 100
    if res == 0 :
        p += 1
    
print(p)