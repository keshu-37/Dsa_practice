L = [1,3,5]
M = [2,4,6]
merge =[]
first  = 0
second = 0

while first < len(L) and second < len(M):
    if L[first] < M[second]:
       merge.append(L[first])
       first +=1
    
    else:
        merge.append(M[second])
        second +=1  

while first < len(L):               # revision
    merge.append(L[first])
    first += 1

while second < len(M):
    merge.append(M[second])
    second += 1

print(merge)