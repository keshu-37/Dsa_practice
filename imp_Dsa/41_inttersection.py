"""
L = [1,3,5,2,6]
M = [1,2,4,6]
s = set(M)
intersection = []

for i in L:
    if i in s:
        intersection.append(i)

print(intersection)

"""

# two pointer approch only when both arrays are in sorted... use brute force or set in unsorted array
L = [1,2,3,6]
M = [1,2,4,6]
intersection = []

i,j = 0,0

while i < len(L) and j < len(M): 
    if L[i] == M[j] and L[i] not in intersection:
        intersection.append(L[i])
        i+=1
        j+=1
    elif L[i] < M[j]:
        i+=1
    else:
        j+=1
print(intersection)        


