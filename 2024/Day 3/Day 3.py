datas = open("Day 3.txt", "r")
datas = datas.read()
datas = datas.split("\n")

# f=[]
# for elt in datas :
#     f.append(elt.split("mul"))

def day3_1(t : list) :
    res = 0
    for elt in t :
        for elt2 in elt :
            if elt2[0] == '(' :
                i = 0
                while i < len(elt2) and i < 9 and elt2[i] != ")" :
                    i += 1
                if i != len(elt2) and i < 9:
                    v = 0
                    while v < len(elt2) and v < 5 and elt2[v] != "," :
                        v += 1
                    if v != len(elt2) and v < 5 :
                        res += int(elt2[1:v]) * int(elt2[v+1:i])
    return res 

def day3_2_2(t : list) :
    res = 0
    for elt in t :
        f = elt.split("mul")
        for elt2 in f :
            if len(elt2) > 0 :
                if elt2[0] == '(' :
                    i = 1
                    while i < len(elt2) and i < 9 and elt2[i] != ")" and elt2[i] in [",","1","2","3","4","5","6","7","8","9","0"]:
                        i += 1
                    if i != len(elt2) and i < 9 and elt2[i] == ")":
                        v = 0
                        while v < len(elt2) and v < 5 and elt2[v] != "," :
                            v += 1
                        if v != len(elt2) and v < 5 :
                            print(elt2[0:i+1])
                            res += int(elt2[1:v]) * int(elt2[v+1:i])
    return res 

def day3_2(t : list) :
    nt = []
    st = ""
    for elt in t :
        st += elt
    tb = [st]
    ta = ["mul(11,2)don't()mul(100,100)do()do()mul(1,1)don't()mul(10,10)"]
    for elt in tb :
        tmp = elt
        i = 0
        s = -1
        while i < len(tmp) :
            if tmp[i:i+7] == "don't()" and s == -1 :
                s = i
            elif tmp[i:i+4] == "do()" and s!= -1 :
                tmp = tmp[0:s] + tmp[i:len(tmp)]
                i = s
                s = -1
            i+=1
            # print(tmp, s,i)
        if s != -1 :
            # print(tmp)
            # print(s, len(tmp))
            tmp = tmp[0:s] 
            # print(tmp)
        print(tmp)
        nt.append(tmp)
    return day3_2_2(nt)

print(day3_2(datas))