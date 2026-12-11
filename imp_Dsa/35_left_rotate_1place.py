l = [1, 2, 3, 4, 5]
first = 0
for i in range(1,len(l)):
    l[first],l[i] = l[i],l[first]
    first +=1
print(l)

"""  # second method
temp = l[0]

for i in range(len(l) - 1):
    l[i] = l[i + 1]

l[-1] = temp

"""