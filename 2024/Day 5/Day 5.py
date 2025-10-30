datas = open("Day 5.txt", "r")
datas = datas.read()
datas = datas.split("\n")

regle = datas[0:1176]
suite = datas[1177:]

def tableau_suite(t : list) :
    for i in range(len(t)) :
        t[i] = t[i].split(",")
        for j in range(len(t[i])) :
            t[i][j] = int(t[i][j])
    return t

def tableau_regle(t : list) :
    d = {}
    for elt in t :
        if int(elt[0:2]) not in d.keys() :
            d[int(elt[0:2])] = [int(elt[3:])]
        else :
            d[int(elt[0:2])].append(int(elt[3:]))
    return d

def test(regle : dict, suite : list) :
    d_elt = {}
    for i in range(len(suite)-1, -1, -1) :
        d_elt[suite[i]] = []
        for j in range(i) :
            d_elt[suite[i]].append(suite[j])
        for elt2 in d_elt[suite[i]] :
            if suite[i] in regle.keys() and elt2 in regle[suite[i]] :
                return False
    return True

def day5_1(regle : list, suite : list) :
    res = 0
    suite = tableau_suite(suite)
    regle = tableau_regle(regle)
    for elt in suite :
        if test(regle, elt) :
            res += elt[len(elt) // 2]
    return res

def recup_suite(regle : list, suite : list) :
    res = []
    suite = tableau_suite(suite)
    for elt in suite :
        if test(regle, elt) == False :
            res.append(elt)
    return res

def day5_2(regle : list, suite : list) :
    regle = tableau_regle(regle)
    suite = recup_suite(regle, suite)
    res = 0
    for elt in suite :
        tmp = elt.copy()
        while test(regle, tmp) == False :
            for i in range(len(tmp)) :
                for j in range(i+1, len(tmp)) :
                    if tmp[j] in regle.keys() and tmp[i] in regle[tmp[j]] :
                        tmp[j] , tmp[i] = tmp[i], tmp[j]
        
        res += tmp[len(tmp) // 2]
    return res




r = [
    "47|53",
    "97|13",
    "97|61",
    "97|47",
    "75|29",
    "61|13",
    "75|53",
    "29|13",
    "97|29",
    "53|29",
    "61|53",
    "97|53",
    "61|29",
    "47|13",
    "75|47",
    "97|75",
    "47|61",
    "75|61",
    "47|29",
    "75|13",
    "53|13"
]

s = [
    "75,47,61,53,29",
    "97,61,53,29,13",
    "75,29,13",
    "75,97,47,61,53",
    "61,13,29",
    "97,13,75,29,47"
]

print(day5_2(regle, suite))