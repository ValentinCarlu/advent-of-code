from math import *
datas = open("Day 1.txt", "r")
datas = datas.read()
datas = datas.split("\n")
for i in range(len(datas)) :
    e = datas[i].split("   ")
    a = [int(e[0]) , int(e[1])]
    datas[i] = a

t1 = []
t2 = []

for elt in datas :
    t1.append(elt[0])
    t2.append(elt[1])

def mini(ta : list, tb : list) :
    mina = inf
    minb = inf
    ia = 0
    ib = 0
    for i in range(len(ta)) :
        if mina > ta[i] :
            mina = ta[i]
            ia = i
        if minb > tb[i] :
            minb = tb[i]
            ib = i
    ta[ia] = inf
    tb[ib] = inf
    return mina , minb

def day1(ta : list, tb : list) :
    res = 0
    for i in range(len(ta)) :
        e = mini(ta,tb)
        tmp = e[0] - e[1]
        if tmp < 0 :
            tmp *= -1
        res += tmp
        """print(ta, tb, res, e)"""
    return res

t11 = [3,4,2,1,3,3]
t22 = [4,3,5,3,9,3]

def compter(t : list, e : int) :
    res = 0
    for elt in t :
        if elt == e :
            res += 1
    return res

def day1_2(ta : list, tb : list) :
    res = 0
    for elt in ta :
        res += elt * compter(tb, elt)
    return res

print(day1_2(t1,t2))