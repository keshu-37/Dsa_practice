l = [1,2,3,3,5,5,2]
count = {}

for i in l:
    if i in count:
        count[i] = count[i] +1
    else:
        count[i] = 1 
print(count[5])