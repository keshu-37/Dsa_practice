a = 153
num = a

digits = 0
sum = 0

for i in range(len(str(a))):
    digits = num % 10 
    sum = sum + digits ** len(str(a))
    num = num//10

if a == sum:
    print("yes")

else:
    print("no")