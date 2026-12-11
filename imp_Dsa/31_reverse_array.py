l = [ 23, 45, 67, 32, 65, 1, 90, 89 ]

def reverse(arr):
    first = 0
    last = len(arr) - 1

    while(first < last):  # revision
        arr[first], arr[last] = arr[last], arr[first]
        first += 1
        last -= 1
    return arr
print(reverse(l))
