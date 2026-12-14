"""
# for un sorted array
L = [1,3,5,2,6]
M = [1,2,4,6]
union = set(L+M)
print(union)
"""

L = [1,2,2,5,6,7]
M = [2,2,4,6]
union = []


i,j = 0,0

while i < len(L) and j < len(M):
  
    if L[i] < M[j]:
        if L[i] not in union:
           union.append(L[i])
        i+=1

    elif L[i] > M[j]:
        if M[j] not in union:
            union.append(M[j])
        j+=1  

    else: 
        if L[i] not in union:
           union.append(L[i])
        i+=1
        j+=1

while i < len(L):
    if L[i] not in union:
        union.append(L[i])
    i += 1

while j < len(M):
    if M[j] not in union:
        union.append(M[j])
    j += 1
print(union)


# most optimal

L = [1,2,2,5,6,7,8]
M = [2,2,4,6]

union = []

i = 0
j = 0

while i < len(L) and j < len(M):

    if L[i] < M[j]:
        if not union or union[-1] != L[i]:
           union.append(L[i])
        i += 1

    elif L[i] > M[j]:
        if not union or union[-1] != M[j]:
           union.append(M[j])
        j += 1

    else:
        if not union or union[-1] != L[i]:
           union.append(L[i])
        i += 1
        j += 1

while i < len(L):
    if not union or union[-1] != L[i]:
       union.append(L[i])
    i += 1

while j < len(M):
    if not union or union[-1] != M[j]:
       union.append(M[j])
    j += 1

print(union)