arr = [0, 1, 0, 3, 12]

first = 0

for second in range(1,len(arr)):    # revision
    if arr[second] != 0:
        arr[first], arr[second] = arr[second], arr[first]
        first += 1
print(arr)