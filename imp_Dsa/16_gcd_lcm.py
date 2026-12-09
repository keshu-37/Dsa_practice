
"""

a = 20
b = 30

d_a= []
d_b= []
common=[]

for i in range(2,b+1): 
    if i <= a and a % i == 0:
        d_a.append(i)
    if b % i == 0:
        d_b.append(i)
for num in d_a:
    if num in d_b:
      common.append(num)
print(f"GCD of {a} and {b} is {max(common)}")
"""


a = 20
b = 30


while b != 0:
    a , b = b , a % b   #

print(a)