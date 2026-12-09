"""
4!= 4 x 3!
3!= 3 x 2 x 1

"""

n = int(input("Enter The Number:"))
factorial = 1
for i in range(2,n+1):
   factorial = factorial * (i)    #

print(factorial)