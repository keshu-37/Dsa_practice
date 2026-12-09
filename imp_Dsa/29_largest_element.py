l = [ 23, 45, 67, 32, 65, 1, 90 ]
a = [100,10000,12000]
def largest(arr):
    large = arr[0]
    for i in range(len(arr)):
       if arr[0] < arr[i]:
          large = arr[i]
    return large
print(largest(a))
print(largest(l))