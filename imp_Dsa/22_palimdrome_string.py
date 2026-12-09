n = str(input("enter your name:")) 
name = list(n)
char = list(name)

first = 0
last = len(n) -1

while first < last:
    temp = char[first] 
    char[first] = char[last]
    char[last] = temp                #swapping logic( revision )
    first += 1
    last -= 1

if char == name :
    print("palindrome")
else:
    print("not a palindrome")