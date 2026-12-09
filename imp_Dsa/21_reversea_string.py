# using two pointers...
name = "keshav"
char = list(name)

first = 0
last = len(name) -1

while first < last:
    char[first], char[last] = char[last], char[first]    #swapping logic( revision )
    first += 1
    last -= 1

print(name)
print(char)