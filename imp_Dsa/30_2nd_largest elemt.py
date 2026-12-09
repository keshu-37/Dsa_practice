l = [ 23, 45, 67, 32, 65, 1, 90, 89 ]
a = [100,10000,12000]

def largest(arr):
    large = arr[0]
    second_large = float('-inf')
    for i in range(len(arr)):
        if large < arr[i]:
            second_large = large  #
            large = arr[i]
        else:
            if second_large < arr[i] and arr[i] != large:
              second_large = arr[i]
    return second_large  

print(largest(l))       