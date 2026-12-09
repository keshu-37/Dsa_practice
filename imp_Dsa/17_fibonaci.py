0, 1, 1, 2, 3, 5, 8

n = int(input("enterthr no:"))
fibbonaci_series = []
first = 0
second = 1

for i in range(1, n+1): 
    fibbonaci_series.append(first + second )
    next = first + second
    first = second
    second = next

print(fibbonaci_series, end= " ")


...

n = int(input("Enter the number: "))

first = 0
second = 1

for i in range(n):
    print(first, end=" ")
                                 
    next_num = first + second
    first = second
    second = next_num  
print(fibbonaci_series, end= " ")