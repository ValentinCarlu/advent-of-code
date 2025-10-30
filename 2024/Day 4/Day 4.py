datas = open("Day 4.txt", "r")
datas = datas.read()
datas = datas.split("\n")

def day4_1(t : list) :
    res = 0
    for i in range(len(t)) :
        for j in range(len(t[i])) :
            if j <= len(t[i])-4 and (t[i][j:j+4] == "XMAS" or t[i][j:j+4] == "SAMX"):
                res += 1
                print(i,j)
            if i <= len(t)-4 and (t[i][j] + t[i+1][j] + t[i+2][j] + t[i+3][j] == "XMAS" or  t[i][j] + t[i+1][j] + t[i+2][j] + t[i+3][j] == "SAMX"):
                res += 1 
                print(i,j)
            if j <= len(t[i])-4 and i <= len(t)-4 and (t[i][j] + t[i+1][j+1] + t[i+2][j+2] + t[i+3][j+3] == "XMAS" or  t[i][j] + t[i+1][j+1] + t[i+2][j+2] + t[i+3][j+3] == "SAMX") :
                res += 1
                print(i,j)
            if j <= len(t[i])-4 and i >= 3 and (t[i][j] + t[i-1][j+1] + t[i-2][j+2] + t[i-3][j+3] == "XMAS" or  t[i][j] + t[i-1][j+1] + t[i-2][j+2] + t[i-3][j+3] == "SAMX") :
                res += 1
                print(i,j)
    return res

def day4_2(t : list) :
    res = 0
    for i in range(1,len(t)-1) :
        for j in range(1,len(t[i])-1) :
            if t[i][j] == "A" and t[i+1][j+1] == "M" and t[i-1][j-1] == "S" and t[i+1][j-1] == "S" and t[i-1][j+1] == "M":
                res += 1
            if t[i][j] == "A" and t[i+1][j+1] == "M" and t[i-1][j-1] == "S" and t[i+1][j-1] == "M" and t[i-1][j+1] == "S":
                res += 1
            if t[i][j] == "A" and t[i+1][j+1] == "S" and t[i-1][j-1] == "M" and t[i+1][j-1] == "M" and t[i-1][j+1] == "S":
                res += 1
            if t[i][j] == "A" and t[i+1][j+1] == "S" and t[i-1][j-1] == "M" and t[i+1][j-1] == "S" and t[i-1][j+1] == "M":
                res += 1
    return res

tab = [
    "MMMSXXMASM",
    "MSAMXMSMSA",
    "AMXSXMAAMM",
    "MSAMASMSMX",
    "XMASAMXAMM",
    "XXAMMXXAMA",
    "SMSMSASXSS",
    "SAXAMASAAA",
    "MAMMMXMMMM",
    "MXMXAXMASX"
]

print(day4_2(datas))