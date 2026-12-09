a = ["flowers", "flowe", "flight"]

prefix = ""

for j in range(len(a[0])):
    for i in range(1,len(a)):
        if a[0][j] != a[i][j]:
            print(prefix)
            exit()
    prefix = prefix + a[0][j]





