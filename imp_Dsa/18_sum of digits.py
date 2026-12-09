a = 23239
b = a
digit = 0
sum = 0


for i in range(len(str(a))):
    digit = b % 10 
    sum = sum + digit
    b = b//10     # doubt

print(sum)