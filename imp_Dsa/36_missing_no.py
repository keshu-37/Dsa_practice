n = 5
l = [1,2,3,5]
sum = 0
sum_a = 0
for i in range(1,n+1):
    sum = sum + i
for i in l:
    sum_a += i

missing = sum - sum_a
print(missing)


"""
# xor approch

n = 5
l = [1,2,3,5]
xor1 = 0
xor2 = 2

for i in range(1,n+1):
   xor1 ^= i


for i in l:
    xor2  ^= i
   

print(xor1 ^ xor2)

"""