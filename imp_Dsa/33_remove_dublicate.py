l = [1,2,3,4,5,6,6,7,7,9]
i = 1
while i < len(l):   # no for loop
    if l[i-1] == l[i]:
        l.pop(l[i])
    else:
        i+=1

print(l)