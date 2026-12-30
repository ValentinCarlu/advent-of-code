d = open("day2.txt", "r").read().split(",")
# d = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124".split(",")
res = 0

for elt in d :
    a,b = elt.split("-") 
    # print(a, b)
    for i in range(int(a), int(b)+1):
        si = str(i)
        if len(si) % 2 == 0 :
            if si[:len(si)//2] == si[len(si)//2:] :
                res += i
    
print(res)