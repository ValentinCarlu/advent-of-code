datas = open("Day 2.txt", "r")
datas = datas.read()
datas = datas.split("\n")

d = []
for elt in datas :
    d.append(elt.split(" "))

df = []

for t in d :
    tmp = []
    for elt in t :
        tmp.append(int(elt))
    df.append(tmp)

def test3(t : list, varia : str, joker : bool) :
    if len(t) == 1 :
        return True
    else :
        if varia == "aug" :
            if t[0] - t[1] < 0 and t[0] - t[1] >= -3 :
                return test(t[1:], varia, joker)
            else :
                if joker == True :
                    return test(t[1:], varia, False) or test([t[0]] + t[2:], varia, False)
                return False
        else :
            if t[0] - t[1] > 0 and t[0] - t[1] <= 3 :
                return test(t[1:], varia, joker)
            else :
                if joker == True :
                    return test(t[1:], varia, False) or test([t[0]] + t[2:], varia, False)
                return False

def test(t : list, varia : str, joker : bool) :
    if len(t) == 1 :
        return True
    else :
        if varia == "aug" :
            if t[0] - t[1] < 0 and t[0] - t[1] >= -3 :
                return test(t[1:], varia, joker)
            else :
                if joker == True :
                    if t[0] > t[1] :
                        return test(t[1:], varia, False)
                    else :
                        return test([t[0]] + t[2:], varia, False)
                return False
        else :
            if t[0] - t[1] > 0 and t[0] - t[1] <= 3 :
                return test(t[1:], varia, joker)
            else :
                if joker == True :
                    if t[0] < t[1] :
                        return test(t[1:], varia, False)
                    else :
                        return test([t[0]] + t[2:], varia, False)
                return False

def day2(t : list) :
    res = 0
    tab = []
    for elt in t :
        tmp = []
        if elt[0] - elt[1] <= 0 :
            tmp.append("aug")
        else : 
            tmp.append("dec")

        if elt[0] - elt[2] <= 0 :
            tmp.append("aug")
        else : 
            tmp.append("dec")

        if elt[0] - elt[3] <= 0 :
            tmp.append("aug")
        else : 
            tmp.append("dec")
        
        a = [tmp.count("aug"),tmp.count("dec")]
        if a.index(max(a)) == 0 :
            res += int(test3(elt, "aug", True))
            if int(test3(elt, "aug", True)) == 1 :
                tab.append([t.index(elt), elt])
        else :
            res += int(test3(elt, "dec", True))
            if int(test3(elt, "dec", True)) == 1 :
                tab.append([t.index(elt), elt])
    return res

def test_test(t : list, varia : str, joker : bool) :
    if len(t) == 1 :
        return True
    else :
        if varia == "aug" :
            if t[0] - t[1] < 0 and t[0] - t[1] >= -3 :
                return test(t[1:], varia, joker)
            else :
                return False
        else :
            if t[0] - t[1] > 0 and t[0] - t[1] <= 3 :
                return test(t[1:], varia, joker)
            else :
                return False

def test_ultime(t : list) :
    croissant = 
    for i in range(len(t) - 1) :
        if t[i+1] - t[i] :


def day2_test(t : list) :
    res = 0 
    tab = []
    for elt in t :
        tempo = []
        # tmp = []
        # if elt[0] - elt[1] <= 0 :
        #     tmp.append("aug")
        # else : 
        #     tmp.append("dec")

        # if elt[0] - elt[2] <= 0 :
        #     tmp.append("aug")
        # else : 
        #     tmp.append("dec")

        # if elt[0] - elt[3] <= 0 :
        #     tmp.append("aug")
        # else : 
        #     tmp.append("dec")
        
        # a = [tmp.count("aug"),tmp.count("dec")]
        # if a.index(max(a)) == 0 :
        #     tempo.append(test_test(elt, "aug", False))
        # else:
        #     tempo.append(test_test(elt, "dec", False))
        elt2 = elt.copy()
        for i in range(len(elt)) :
            tmp = []
            if elt[0] - elt[1] <= 0 :
                tmp.append("aug")
            else : 
                tmp.append("dec")

            if elt[0] - elt[2] <= 0 :
                tmp.append("aug")
            else : 
                tmp.append("dec")

            if elt[0] - elt[3] <= 0 :
                tmp.append("aug")
            else : 
                tmp.append("dec")
            
            a = [tmp.count("aug"),tmp.count("dec")]
            if a.index(max(a)) == 0 :
                tempo.append(test_test(elt2[0:i] + elt2[i+1:], "aug", False))
            else:
                tempo.append(test_test(elt2[0:i] + elt2[i+1:], "dec", False))
        if True in tempo :
            res += 1
            tab.append([t.index(elt), elt])
    return res, tab

def test2(t : list, varia : str) :
    joker = "a"
    if varia == "aug" :
        for i in range(len(t)-1) :
            if not(t[i] - t[i+1] < 0 and t[i+1] - t[i+1] >= -3) and joker != f"{i-1}" :
                if joker == "a" :
                    joker = f"{i}"
                else :
                    return False
    else :
        for i in range(len(t)-1) :
            if not(t[0] - t[1] > 0 and t[0] - t[1] <= 3) and joker != f"{i-1}" :
                if joker == "a" :
                    joker = f"{i}"
                else :
                    return False
    return True

te = [
    [7, 6, 4, 2, 1],
    [1, 2, 7, 8, 9],
    [9, 7, 6, 2, 1],
    [1, 3, 2, 4, 5],
    [8, 6, 4, 4, 1],
    [1, 3, 6, 7, 9]
]

tw = [
    [7, 1, 4, 0, 2],
    [1, 2, 7, 8, 9],
    [9, 7, 6, 2, 1],
    [1, 3, 2, 4, 5],
    [8, 6, 4, 4, 1],
    [1, 3, 6, 7, 9]
]


# for elt in df[0:50] :
#     if day2_test([elt]) == 0 :
#         print(elt, day2_test([elt]))

# t1 = day2(df)
# t2 = day2_test(df)

# for elt in t2 :
#     if elt not in t1 :
#         print(elt)

print(day2_test(tw))