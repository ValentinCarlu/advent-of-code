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

graines = list(map(int,datas[0][7:].split(" ")))
b = [False for _ in range(len(graines))]

i = 0
while i < len(datas) - 1 :
    if datas[i] == "" or datas[i][0] not in "1234567890" :
        b = [False for _ in range(len(graines))]
        i += 1
        continue

    dest, source, pas = map(int,datas[i].split())

    for j in range(len(graines)):
        if not b[j] and graines[j] >= source and graines[j] < source + pas :
            graines[j] = dest + graines[j] - source 
            b[j] = True

    # print(graines, dest, source, pas)
    i += 1

print(min(graines))